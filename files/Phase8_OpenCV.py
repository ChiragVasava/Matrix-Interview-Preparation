"""Matrix AI/ML practice. Run with python Phase8_OpenCV.py
Dependencies: numpy, opencv-contrib-python, scikit-image, matplotlib.
Default: local example photo, synthetic textures, and a temporary test video.
--plot shows the processing steps. --webcam opens a camera preview until Q.
No live frames are saved. --out NEW_FOLDER saves only the sample outputs.
"""
import argparse
from pathlib import Path
from tempfile import TemporaryDirectory
import cv2 as cv
import numpy as np
from skimage import data


def scene():
    """A noisy image with two bright objects and uneven illumination."""
    rng = np.random.default_rng(42)
    x = np.linspace(25, 115, 240)
    a = np.tile(x, (160, 1))
    cv.rectangle(a, (32, 43), (101, 117), 158, -1)
    cv.circle(a, (174, 78), 40, 198, -1)
    cv.circle(a, (174, 78), 8, 75, -1)
    a = np.clip(a + rng.normal(0, 6, a.shape), 0, 255).astype('uint8')
    a[rng.random(a.shape) < 0.018] = 255
    return a


def preprocess(gray):
    clean = cv.medianBlur(gray, 5)
    smooth = cv.GaussianBlur(clean, (5, 5), 0)
    _, mask = cv.threshold(smooth, 135, 255, cv.THRESH_BINARY)
    kernel = np.ones((5, 5), np.uint8)
    edges = cv.Canny(smooth, 50, 120)
    contours, _ = cv.findContours(mask, cv.RETR_EXTERNAL, cv.CHAIN_APPROX_SIMPLE)
    boxed = cv.cvtColor(gray, cv.COLOR_GRAY2BGR)
    boxes = sorted(cv.boundingRect(c) for c in contours if cv.contourArea(c) >= 100)
    for x, y, w, h in boxes:
        cv.rectangle(boxed, (x, y), (x+w-1, y+h-1), (0, 230, 255), 2)
    print("Object boxes", boxes)
    return {
        "Input": gray, "Median": clean, "Equalized": cv.equalizeHist(clean),
        "Binary": mask, "Erosion": cv.erode(mask, kernel),
        "Dilation": cv.dilate(mask, kernel), "Canny": edges, "Boxes": boxed
    }


def plot_steps(steps):
    import matplotlib.pyplot as plt
    fig, axes = plt.subplots(2, 4, figsize=(12, 5.1))
    fig.subplots_adjust(left=.02, right=.98, top=.82, bottom=.13, wspace=.065, hspace=.37)
    titles = ["1   Noisy input", "2   Median filter", "Equalized contrast", "3   Binary mask",
              "Eroded mask", "Dilated mask", "Canny edges", "4   Bounding boxes"]
    for ax, title, a in zip(axes.flat, titles, steps.values()):
        if a.ndim == 3:
            a = cv.cvtColor(a, cv.COLOR_BGR2RGB)
        ax.imshow(a, cmap="gray", vmin=0, vmax=255, interpolation="nearest")
        ax.set_title(title, loc="left", fontsize=11, fontweight="bold", color="#173a54")
        ax.axis("off")
    fig.suptitle("Finding two objects in a noisy image", x=.02, y=.982, ha="left",
                 fontsize=17, fontweight="bold", color="#132f45")
    fig.text(.02, .066, "Numbered panels follow the detection path. A Gaussian blur precedes the binary threshold and Canny edge detection.",
             fontsize=10, color="#23465b")
    fig.text(.02, .022, "Erosion and dilation each start from the same binary mask. The boxes use external contours, so the central hole adds no box.",
             fontsize=10, color="#23465b")
    return fig


def transform(img):
    crop = img[20:100, 30:150]
    small = cv.resize(crop, (60, 40), interpolation=cv.INTER_AREA)
    rotated = cv.rotate(small, cv.ROTATE_90_CLOCKWISE)
    print("Crop / resize / rotate", crop.shape, small.shape, rotated.shape)
    ok, buf = cv.imencode(".png", rotated)
    if not ok:
        raise RuntimeError("PNG encoding failed")
    restored = cv.imdecode(np.frombuffer(buf.tobytes(), np.uint8), cv.IMREAD_COLOR)
    assert np.array_equal(restored, rotated)
    print("PNG round trip", True)
    return rotated


def detect(img, detector):
    gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
    faces = detector.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=6,
                                      minSize=(80, 80))
    result = img.copy()
    for x, y, w, h in faces:
        cv.rectangle(result, (x,y), (x+w-1,y+h-1), (0,255,0), 2)
        cv.putText(result, "Face", (x,max(18,y-7)), cv.FONT_HERSHEY_SIMPLEX,
                   0.6, (0,255,0), 2)
    return result, faces


def lbp_demo():
    a = np.array([[60,45,70],[20,50,55],[80,40,50]])
    ring = a[[0,0,0,1,2,2,2,1],[0,1,2,2,2,1,0,0]]
    bits = ''.join('1' if v >= a[1,1] else '0' for v in ring)
    print("Clockwise LBP", bits, int(bits, 2))
    # Toy texture labels, not people. This is an API smoke test.
    y, x = np.indices((128, 128))
    vertical = ((x // 8 % 2)*255).astype('uint8')
    horizontal = ((y // 8 % 2)*255).astype('uint8')
    m = cv.face.LBPHFaceRecognizer_create()
    m.train([vertical, horizontal], np.array([1,2], np.int32))
    label, distance = m.predict(np.roll(vertical, 1, axis=1))
    print("LBPH texture label / distance", label, round(distance, 3))
    print("Histogram shape", m.getHistograms()[0].shape)


def make_clip(path):
    writer = cv.VideoWriter(str(path), cv.VideoWriter_fourcc(*"MJPG"), 10, (240,160))
    if not writer.isOpened():
        raise RuntimeError("MJPG encoder unavailable")
    try:
        for i in range(12):
            frame = np.zeros((160,240,3), np.uint8)
            cv.rectangle(frame, (10+i*10,50), (40+i*10,90), (255,255,255), -1)
            writer.write(frame)
    finally:
        writer.release()


def capture(source, preview=False):
    cap = cv.VideoCapture(source)
    count = 0
    try:
        if not cap.isOpened():
            raise RuntimeError("Cannot open video source. Check permissions and index.")
        while True:
            ok, frame = cap.read()
            if not ok:
                break
            count += 1
            gray = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)
            if preview:
                cv.imshow("Camera - Q to quit", gray)
                if cv.waitKey(1) & 0xff in (ord('q'), ord('Q'), 27):
                    break
    finally:
        cap.release()
        if preview:
            cv.destroyAllWindows()
    print("Frames read", count)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--webcam", action="store_true")
    parser.add_argument("--plot", action="store_true")
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    with TemporaryDirectory() as tmp:
        folder = args.out if args.out else Path(tmp)
        if args.out:
            folder.mkdir(parents=True, exist_ok=False)
        def save(name, arr):
            if not cv.imwrite(str(folder / name), arr):
                raise OSError("Could not write " + name)
        save("input.png", scene())
        img = cv.imread(str(folder / "input.png"), cv.IMREAD_COLOR)
        if img is None:
            raise OSError("Cannot read input.png")
        steps = preprocess(cv.cvtColor(img, cv.COLOR_BGR2GRAY))
        for name, a in steps.items():
            save("step_" + name + ".png", a)
        save("rotated.png", transform(img))
        cascade = cv.CascadeClassifier(cv.data.haarcascades + "haarcascade_frontalface_default.xml")
        if cascade.empty():
            raise RuntimeError("Missing frontal-face cascade")
        photo = cv.cvtColor(data.astronaut(), cv.COLOR_RGB2BGR)
        labeled, boxes = detect(photo, cascade)
        print("Sample face boxes", np.asarray(boxes).tolist())
        save("face_detection.png", labeled)
        lbp_demo()
        path = Path(tmp) / "test.avi"
        make_clip(path)
        capture(str(path))
        if args.plot:
            import matplotlib.pyplot as plt
            plot_steps(steps)
            plt.show()
        if args.webcam:
            capture(0, preview=True)


if __name__ == "__main__":
    main()
