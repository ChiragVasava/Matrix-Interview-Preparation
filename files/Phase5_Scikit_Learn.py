"""Matrix Comsec AI/ML preparation. Run with python Phase5_Scikit_Learn.py
Requires numpy, pandas, scipy, scikit-learn, joblib and matplotlib.
Use --only 4 to run a single example or --plots to display the ROC and PR curves.
Use --save PATH to save the complete fitted pipeline in example 13 at a new path.
Examples use built-in or illustrative data. No network access is needed.
"""
import argparse
from tempfile import TemporaryDirectory
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from scipy.stats import loguniform
from sklearn.cluster import KMeans
from sklearn.compose import ColumnTransformer
from sklearn.datasets import (
    load_iris, load_wine, load_digits, load_breast_cancer, load_diabetes
)
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.metrics import (
    accuracy_score, classification_report, confusion_matrix, f1_score,
    mean_absolute_error, mean_squared_error, r2_score, recall_score,
    silhouette_score, davies_bouldin_score, calinski_harabasz_score,
    adjusted_rand_score, roc_auc_score, average_precision_score,
    roc_curve, precision_recall_curve
)
from sklearn.model_selection import (
    train_test_split, StratifiedKFold, cross_val_score, GridSearchCV,
    RandomizedSearchCV
)
from sklearn.naive_bayes import GaussianNB
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import Pipeline, make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier


def split_classification(loader):
    X, y = loader(return_X_y=True)
    return train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)


def folds():
    return StratifiedKFold(n_splits=5, shuffle=True, random_state=42)


def regression():
    X, y = load_diabetes(return_X_y=True)
    a, b, c, d = train_test_split(X, y, test_size=0.2, random_state=42)
    model = LinearRegression().fit(a, c)
    pred = model.predict(b)
    mse = mean_squared_error(d, pred)
    print("MAE", round(mean_absolute_error(d, pred), 3))
    print("MSE", round(mse, 3))
    print("RMSE", round(np.sqrt(mse), 3))
    print("R2", round(r2_score(d, pred), 4))


def logistic():
    Xtr, Xte, ytr, yte = split_classification(load_breast_cancer)
    model = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))
    model.fit(Xtr, ytr)
    pred = model.predict(Xte)
    # In this educational dataset, malignant is class 0.
    print("Label order", model.classes_)
    print(confusion_matrix(yte, pred, labels=[0, 1]))
    print("Accuracy", round(accuracy_score(yte, pred), 4))
    print("Recall for class 0", round(recall_score(yte, pred, pos_label=0), 4))
    print("AUC for class 0", round(roc_auc_score(yte == 0, model.predict_proba(Xte)[:, 0]), 4))


def classify(loader, model):
    Xtr, Xte, ytr, yte = split_classification(loader)
    model.fit(Xtr, ytr)
    pred = model.predict(Xte)
    print("Shapes", Xtr.shape, Xte.shape)
    print("Correct", int((pred == yte).sum()), "of", len(yte))
    print("Accuracy", round(accuracy_score(yte, pred), 4))
    print("Macro F1", round(f1_score(yte, pred, average="macro"), 4))
    print("First prediction", model.predict(Xte[:1]))
    if loader is load_iris:
        print(confusion_matrix(yte, pred))


def clustering():
    X = [[1], [3], [7], [9]]
    model = KMeans(n_clusters=2, n_init=10, random_state=42)
    labels = model.fit_predict(X)
    print("Labels", labels)
    print("Centers", model.cluster_centers_.ravel())
    print("Inertia", model.inertia_)
    print("Silhouette", round(silhouette_score(X, labels), 4))
    print("Davies-Bouldin", round(davies_bouldin_score(X, labels), 4))
    print("Calinski-Harabasz", calinski_harabasz_score(X, labels))
    print("ARI", adjusted_rand_score([1, 1, 0, 0], labels))


def categories():
    return make_pipeline(SimpleImputer(strategy="most_frequent"),
                         OneHotEncoder(handle_unknown="ignore", sparse_output=False))


def cleaning():
    train = pd.DataFrame({"age": [20, 30, np.nan, 40], "city": ["A", "B", "A", np.nan]})
    test = pd.DataFrame({"age": [np.nan, 50], "city": ["B", "C"]})
    prep = ColumnTransformer([
        ("num", SimpleImputer(strategy="median"), ["age"]),
        ("cat", categories(), ["city"])
    ])
    print(prep.fit_transform(train))
    print(prep.transform(test))


def metrics():
    y = [0] * 60 + [1] * 40
    pred = [0] * 50 + [1] * 10 + [0] * 5 + [1] * 35
    cm = confusion_matrix(y, pred, labels=[0, 1])
    print(cm)
    tn, fp, fn, tp = cm.ravel()
    print("Specificity", round(tn / (tn + fp), 4))
    print(classification_report(y, pred, digits=3, zero_division=0))
    y3 = [0] * 6 + [1] * 3 + [2]
    p3 = [0] * 5 + [1, 0, 1, 1, 1]
    print(confusion_matrix(y3, p3))
    print(classification_report(y3, p3, digits=4, zero_division=0))
    y, score = [1, 0, 1, 0], [.9, .8, .4, .1]
    print("AUC", roc_auc_score(y, score))
    print("AP", round(average_precision_score(y, score), 4))


def compare():
    Xtr, Xte, ytr, yte = split_classification(load_wine)
    models = {
        "Baseline": DummyClassifier(strategy="most_frequent"),
        "Logistic": make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000)),
        "Tree": DecisionTreeClassifier(max_depth=3, random_state=42),
        "KNN": make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=5))
    }
    means = {}
    for name, model in models.items():
        s = cross_val_score(model, Xtr, ytr, cv=folds(), scoring="f1_macro")
        means[name] = s.mean()
        print(name, round(s.mean(), 4), round(s.std(), 4))
    winner = max(means, key=means.get)
    final = models[winner].fit(Xtr, ytr)
    print("Winner", winner, "Test macro F1", round(f1_score(yte, final.predict(Xte), average="macro"), 4))


def grid_search():
    Xtr, Xte, ytr, yte = split_classification(load_digits)
    pipe = Pipeline([("scale", "passthrough"), ("knn", KNeighborsClassifier())])
    grid = {"scale": ["passthrough", StandardScaler()],
            "knn__n_neighbors": [1, 3, 5],
            "knn__weights": ["uniform", "distance"]}
    search = GridSearchCV(pipe, grid, cv=folds(), scoring="accuracy")
    search.fit(Xtr, ytr)
    print(search.best_params_)
    print("CV accuracy", round(search.best_score_, 4))
    print("Test accuracy", round(search.score(Xte, yte), 4))


def full_pipeline(output=None):
    X = pd.DataFrame({
        "hours": [1, 2, np.nan, 4, 5, 6, 7, 8, 2.5, 3, 4.5, 5.5, 1.5, 2.2, 5.2, 6.2, 7.2, 3.2, 4.2, np.nan],
        "mode": ["A", "B", np.nan, "A", "B"] * 4
    })
    y = [0, 0, 0, 0, 1, 1, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 1, 0, 1, 0]
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=.25, random_state=42, stratify=y)
    numeric = make_pipeline(SimpleImputer(strategy="median"), StandardScaler())
    prep = ColumnTransformer([("num", numeric, ["hours"]), ("cat", categories(), ["mode"])])
    model = make_pipeline(prep, LogisticRegression(max_iter=1000))
    model.fit(Xtr, ytr)
    print("Test accuracy", model.score(Xte, yte))
    print(confusion_matrix(yte, model.predict(Xte)))
    new = pd.DataFrame({"hours": [2, 7], "mode": ["C", "A"]})
    print("New probabilities", model.predict_proba(new)[:, 1].round(4))
    with TemporaryDirectory() as directory:
        path = Path(output) if output else Path(directory) / "model.joblib"
        # Exclusive mode protects any previous model at the same location.
        with path.open("xb") as stream:
            joblib.dump(model, stream)
        # Load only the trusted artifact produced by this program.
        restored = joblib.load(path)
        assert np.array_equal(restored.predict(new), model.predict(new))
        print("Reloaded predictions", restored.predict(new))
        if output:
            print("Saved", path)


def random_search():
    Xtr, Xte, ytr, yte = split_classification(load_iris)
    pipe = Pipeline([("scale", StandardScaler()), ("svc", SVC(kernel="rbf"))])
    params = {"svc__C": loguniform(.1, 100), "svc__gamma": loguniform(.001, 1)}
    search = RandomizedSearchCV(pipe, params, n_iter=8, cv=folds(), scoring="f1_macro", random_state=42)
    search.fit(Xtr, ytr)
    print("Best", {k: round(float(v), 4) for k, v in search.best_params_.items()})
    print("CV macro F1", round(search.best_score_, 4))
    print("Test macro F1", round(search.score(Xte, yte), 4))


def plot_curves():
    import matplotlib.pyplot as plt
    y, scores = [1, 0, 1, 0], [.9, .8, .4, .1]
    fpr, tpr, _ = roc_curve(y, scores)
    precision, recall, _ = precision_recall_curve(y, scores)
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.6), layout="constrained")
    left, right = axes
    left.plot([0, 1], [0, 1], "--", color="#98a6b4", label="Random ranking")
    left.plot(fpr, tpr, "o-", color="#006783", lw=2.5)
    left.set(xlabel="False-positive rate", ylabel="True-positive rate (recall)")
    right.axhline(.5, ls="--", color="#98a6b4", label="Positive fraction")
    right.step(recall, precision, where="post", color="#984421", lw=2.5)
    right.plot(recall, precision, "o", color="#984421")
    right.set(xlabel="Recall", ylabel="Precision")
    for ax, title in zip(axes, ["ROC curve     AUC = 0.750", "Precision–recall curve     AP = 0.833"]):
        ax.set(xlim=(-.05, 1.05), ylim=(-.05, 1.05))
        ax.set_title(title, loc="left", weight="bold", pad=12)
        ax.grid(alpha=.18)
        ax.set_axisbelow(True)
        ax.spines[["top", "right"]].set_visible(False)
        ax.legend(loc="lower right", frameon=False)
    for ax, points in [(left, [(0,.5,"0.90",8,0),(.5,.5,"0.80",8,-15),(.5,1,"0.40",8,-16),(1,1,"0.10",-34,-16)]),
                       (right, [(.5,1,"0.90",8,-16),(.5,.5,"0.80",8,-15),(1,2/3,"0.40",-35,8),(1,.5,"0.10",-35,-16)])]:
        for x, y0, label, dx, dy in points:
            ax.annotate(label, (x,y0), xytext=(dx,dy), textcoords="offset points", fontsize=10)
    fig.supxlabel("Numbers beside points show decision thresholds.", fontsize=10, color="#465766")
    return fig


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--only", type=int, choices=range(1,15))
    parser.add_argument("--plots", action="store_true")
    parser.add_argument("--save", help="New .joblib file for example 13")
    args = parser.parse_args()
    if args.save and args.only not in (None, 13):
        parser.error("--save requires example 13")
    examples = [
        ("Linear regression", regression), ("Logistic regression", logistic),
        ("Decision tree", lambda: classify(load_iris, DecisionTreeClassifier(max_depth=3, random_state=42))),
        ("KNN", lambda: classify(load_digits, KNeighborsClassifier(n_neighbors=3))),
        ("K-Means", clustering), ("Gaussian Naive Bayes", lambda: classify(load_wine, GaussianNB())),
        ("SVM", lambda: classify(load_wine, make_pipeline(StandardScaler(), SVC(kernel="rbf", C=1)))),
        ("Random forest", lambda: classify(load_digits, RandomForestClassifier(n_estimators=100, random_state=42))),
        ("Preprocessing", cleaning), ("Confusion matrices and metrics", metrics),
        ("Model comparison", compare), ("Grid search", grid_search),
        ("Full pipeline", lambda: full_pipeline(args.save)), ("Randomized search", random_search)
    ]
    for n, (name, run) in enumerate(examples, 1):
        if args.only in (None, n):
            print(f"\n{n}. {name}")
            run()
    if args.plots:
        import matplotlib.pyplot as plt
        plot_curves()
        plt.show()


if __name__ == "__main__":
    main()
