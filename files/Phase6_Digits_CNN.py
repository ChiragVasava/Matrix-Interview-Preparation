"""Train a small CPU CNN on scikit-learn's bundled 8x8 Digits dataset.
Run with python Phase6_Digits_CNN.py
Add --plot to display a digit and an actual learned feature map.
Dependencies: torch, scikit-learn, numpy and optionally matplotlib.
"""
import argparse

import numpy as np
import torch
from torch import nn
from torch.utils.data import DataLoader, TensorDataset
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.metrics import f1_score


def train():
    torch.manual_seed(42)
    torch.set_num_threads(1)
    digits = load_digits()
    # Fixed pixel scale (0 to 16), then add one grayscale channel.
    X = torch.tensor(digits.images, dtype=torch.float32).unsqueeze(1) / 16
    y = torch.tensor(digits.target, dtype=torch.long)
    Xtr, Xte, ytr, yte = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y.numpy()
    )
    batches = DataLoader(TensorDataset(Xtr, ytr), batch_size=32, shuffle=True)
    model = nn.Sequential(
        nn.Conv2d(1, 8, kernel_size=3, padding=1),  # (B, 8, 8, 8)
        nn.ReLU(),
        nn.MaxPool2d(2),                           # (B, 8, 4, 4)
        nn.Flatten(),                               # (B, 128)
        nn.Linear(128, 10)                          # raw scores for digits 0 to 9
    )
    print("Train / test", len(Xtr), len(Xte))
    print("Parameters", sum(p.numel() for p in model.parameters()))
    print("Batches per epoch", len(batches))
    criterion = nn.CrossEntropyLoss()
    optimizer = torch.optim.Adam(model.parameters(), lr=0.005)
    model.train()
    for epoch in range(12):
        total = 0.0
        for xb, yb in batches:
            optimizer.zero_grad()
            loss = criterion(model(xb), yb)
            loss.backward()
            optimizer.step()
            total += loss.item() * len(yb)
        if epoch in (0, 5, 11):
            print(f"Epoch {epoch+1:2d}  mean training loss {total/len(Xtr):.4f}")

    model.eval()
    with torch.no_grad():
        logits = model(Xte)
        pred = logits.argmax(dim=1)
    print("Correct", int((pred == yte).sum()), "of", len(yte))
    print(f"Accuracy {(pred == yte).float().mean().item():.4f}")
    print(f"Macro F1 {f1_score(yte.numpy(), pred.numpy(), average='macro'):.4f}")
    print("First actual / prediction", yte[0].item(), pred[0].item())
    return model, Xte[:1], yte[0].item()


@torch.no_grad()
def feature_figure(model, image, label):
    """Show one learned channel. The last three panels share a numerical scale."""
    import matplotlib.pyplot as plt
    from matplotlib.colors import TwoSlopeNorm
    raw = model[0](image)
    active = model[1](raw)
    pooled = model[2](active)
    channel = 5  # Sixth filter, showing both signs in the example run.
    maps = [x[0, channel].numpy() for x in (raw, active, pooled)]
    vmax = max(float(np.abs(maps[0]).max()), 1e-6)
    norm = TwoSlopeNorm(vmin=-vmax, vcenter=0, vmax=vmax)
    fig, axes = plt.subplots(1, 4, figsize=(11, 3.65))
    fig.subplots_adjust(left=.025, right=.91, bottom=.21, top=.79, wspace=.15)
    fig.suptitle(f"Inside the CNN   /   Digit {label}, filter {channel + 1} of 8",
                 x=.025, ha="left", y=.982, fontsize=17, fontweight="bold", color="#152b42")
    axes[0].imshow(image[0, 0], cmap="gray", vmin=0, vmax=1, interpolation="nearest")
    for ax, matrix in zip(axes[1:], maps):
        im = ax.imshow(matrix, cmap="RdBu_r", norm=norm, interpolation="nearest")
    for ax, title in zip(axes, ["Input  ·  8 × 8", "Convolution  ·  8 × 8",
                                 "ReLU  ·  8 × 8", "Max pool  ·  4 × 4"]):
        ax.set_title(title, fontsize=12, pad=9, color="#152b42")
        ax.axis("off")
    bar = fig.colorbar(im, cax=fig.add_axes([.925, .215, .012, .57]), ticks=[-vmax,0,vmax])
    bar.ax.set_yticklabels([f"{-vmax:.2f}", "0", f"{vmax:.2f}"])
    bar.outline.set_visible(False)
    fig.text(.025, .102, "Blue shows negative responses. ReLU sets them to zero (white). Red shows positive responses.",
             fontsize=11, color="#243f54")
    fig.text(.025, .035, "Max pooling keeps the largest value from each 2 × 2 region. The color scale applies to the last three panels.",
             fontsize=10, color="#465b6b")
    return fig


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plot", action="store_true")
    args = parser.parse_args()
    trained, sample, actual = train()
    if args.plot:
        import matplotlib.pyplot as plt
        feature_figure(trained, sample, actual)
        plt.show()
