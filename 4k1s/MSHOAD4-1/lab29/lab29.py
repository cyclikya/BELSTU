import matplotlib.pyplot as plt
import mglearn
from sklearn.datasets import load_breast_cancer, make_blobs
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler, StandardScaler
from sklearn.svm import SVC


# Различные способы масштабирования данных
mglearn.plots.plot_scaling()
plt.show()


# Масштабирование набора Breast Cancer вручную
cancer = load_breast_cancer()
X_train, X_test, y_train, y_test = train_test_split(
    cancer.data,
    cancer.target,
    random_state=1,
)
print("Форма обучающего набора:", X_train.shape)
print("Форма тестового набора:", X_test.shape)

min_on_training = X_train.min(axis=0)
range_on_training = (X_train - min_on_training).max(axis=0)
X_train_scaled = (X_train - min_on_training) / range_on_training

print("Форма преобразованного массива: {}".format(X_train_scaled.shape))
print("min до масштабирования:\n{}".format(X_train.min(axis=0)))
print("max до масштабирования:\n{}".format(X_train.max(axis=0)))
print("min после масштабирования:\n{}".format(X_train_scaled.min(axis=0)))
print("max после масштабирования:\n{}".format(X_train_scaled.max(axis=0)))

# К тестовым данным применяем параметры только обучающего набора
X_test_scaled = (X_test - min_on_training) / range_on_training
print("min тестового набора после масштабирования:\n{}".format(X_test_scaled.min(axis=0)))
print("max тестового набора после масштабирования:\n{}".format(X_test_scaled.max(axis=0)))


# Правильное и неправильное масштабирование обучающих и тестовых данных
X, _ = make_blobs(n_samples=50, centers=5, random_state=4, cluster_std=2)
X_train, X_test = train_test_split(X, random_state=5, test_size=0.1)

fig, axes = plt.subplots(1, 3, figsize=(13, 4))
axes[0].scatter(
    X_train[:, 0], X_train[:, 1], c=[mglearn.cm2(0)], label="Обучающий набор", s=60
)
axes[0].scatter(
    X_test[:, 0], X_test[:, 1], marker="^", c=[mglearn.cm2(1)],
    label="Тестовый набор", s=60
)
axes[0].legend(loc="upper left")
axes[0].set_title("Исходные данные")

scaler = MinMaxScaler()
scaler.fit(X_train)
X_train_scaled = scaler.transform(X_train)
X_test_scaled = scaler.transform(X_test)

axes[1].scatter(
    X_train_scaled[:, 0], X_train_scaled[:, 1], c=[mglearn.cm2(0)],
    label="Обучающий набор", s=60
)
axes[1].scatter(
    X_test_scaled[:, 0], X_test_scaled[:, 1], marker="^", c=[mglearn.cm2(1)],
    label="Тестовый набор", s=60
)
axes[1].set_title("Масштабированные данные")

# Ошибка: отдельный scaler обучается на тестовом наборе
test_scaler = MinMaxScaler()
test_scaler.fit(X_test)
X_test_scaled_badly = test_scaler.transform(X_test)

axes[2].scatter(
    X_train_scaled[:, 0], X_train_scaled[:, 1], c=[mglearn.cm2(0)],
    label="Обучающий набор", s=60
)
axes[2].scatter(
    X_test_scaled_badly[:, 0], X_test_scaled_badly[:, 1], marker="^",
    c=[mglearn.cm2(1)], label="Тестовый набор", s=60
)
axes[2].set_title("Неправильно масштабированные данные")

for ax in axes:
    ax.set_xlabel("Признак 0")
    ax.set_ylabel("Признак 1")
plt.show()


# Два равнозначных способа стандартизации
scaler = StandardScaler()
X_scaled = scaler.fit(X).transform(X)
X_scaled_directly = scaler.fit_transform(X)
print("Два способа StandardScaler совпадают:", (X_scaled == X_scaled_directly).all())


# Влияние масштабирования на качество SVM
X_train, X_test, y_train, y_test = train_test_split(
    cancer.data,
    cancer.target,
    random_state=0,
)
svm = SVC(C=100)
svm.fit(X_train, y_train)
print("Правильность без масштабирования: {:.2f}".format(svm.score(X_test, y_test)))

scaler = MinMaxScaler()
scaler.fit(X_train)
X_train_scaled = scaler.transform(X_train)
X_test_scaled = scaler.transform(X_test)
svm.fit(X_train_scaled, y_train)
print(
    "Правильность после MinMaxScaler: {:.2f}".format(
        svm.score(X_test_scaled, y_test)
    )
)

scaler = StandardScaler()
scaler.fit(X_train)
X_train_scaled = scaler.transform(X_train)
X_test_scaled = scaler.transform(X_test)
svm.fit(X_train_scaled, y_train)
print(
    "Правильность после StandardScaler: {:.2f}".format(
        svm.score(X_test_scaled, y_test)
    )
)
