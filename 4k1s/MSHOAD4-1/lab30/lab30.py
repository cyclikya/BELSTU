import matplotlib.pyplot as plt
import mglearn
import numpy as np
from sklearn.datasets import fetch_lfw_people, load_breast_cancer
from sklearn.decomposition import PCA
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler


# Иллюстрация принципа анализа главных компонент
mglearn.plots.plot_pca_illustration()
plt.show()


# Распределения 30 признаков набора Breast Cancer
cancer = load_breast_cancer()
fig, axes = plt.subplots(15, 2, figsize=(10, 20))
malignant = cancer.data[cancer.target == 0]
benign = cancer.data[cancer.target == 1]
ax = axes.ravel()

for i in range(30):
    _, bins = np.histogram(cancer.data[:, i], bins=50)
    ax[i].hist(malignant[:, i], bins=bins, color=mglearn.cm3(0), alpha=0.5)
    ax[i].hist(benign[:, i], bins=bins, color=mglearn.cm3(2), alpha=0.5)
    ax[i].set_title(cancer.feature_names[i])
    ax[i].set_yticks(())

ax[0].set_xlabel("Значение признака")
ax[0].set_ylabel("Частота")
ax[0].legend(["злокачественная", "доброкачественная"], loc="best")
fig.tight_layout()
plt.show()


# Стандартизация и сокращение 30 признаков до двух главных компонент
scaler = StandardScaler()
X_scaled = scaler.fit_transform(cancer.data)

pca = PCA(n_components=2)
pca.fit(X_scaled)
X_pca = pca.transform(X_scaled)

print("Форма исходного массива: {}".format(X_scaled.shape))
print("Форма после сокращения размерности: {}".format(X_pca.shape))

plt.figure(figsize=(8, 8))
mglearn.discrete_scatter(X_pca[:, 0], X_pca[:, 1], cancer.target)
plt.legend(cancer.target_names, loc="best")
plt.gca().set_aspect("equal")
plt.xlabel("Первая главная компонента")
plt.ylabel("Вторая главная компонента")
plt.show()

print("Форма главных компонент: {}".format(pca.components_.shape))
print("Компоненты PCA:\n{}".format(pca.components_))

plt.matshow(pca.components_, cmap="viridis")
plt.yticks([0, 1], ["Первая компонента", "Вторая компонента"])
plt.colorbar()
plt.xticks(
    range(len(cancer.feature_names)),
    cancer.feature_names,
    rotation=60,
    ha="left",
)
plt.xlabel("Характеристика")
plt.ylabel("Главные компоненты")
plt.show()


# Набор изображений лиц LFW
people = fetch_lfw_people(min_faces_per_person=20, resize=0.7)
image_shape = people.images[0].shape

fig, axes = plt.subplots(
    2,
    5,
    figsize=(15, 8),
    subplot_kw={"xticks": (), "yticks": ()},
)
for target, image, axis in zip(people.target, people.images, axes.ravel()):
    axis.imshow(image, cmap="gray")
    axis.set_title(people.target_names[target])
plt.show()

print("Форма массива изображений лиц: {}".format(people.images.shape))
print("Количество классов: {}".format(len(people.target_names)))

counts = np.bincount(people.target)
for i, (count, name) in enumerate(zip(counts, people.target_names)):
    print("{0:25} {1:3}".format(name, count), end="   ")
    if (i + 1) % 3 == 0:
        print()
print()


# Оставляем не более 50 изображений каждого человека
mask = np.zeros(people.target.shape, dtype=bool)
for target in np.unique(people.target):
    mask[np.where(people.target == target)[0][:50]] = True

X_people = people.data[mask]
y_people = people.target[mask]
X_people = X_people / 255.0

X_train, X_test, y_train, y_test = train_test_split(
    X_people,
    y_people,
    stratify=y_people,
    random_state=0,
)

# Классификация исходных пикселей методом одного ближайшего соседа
knn = KNeighborsClassifier(n_neighbors=1)
knn.fit(X_train, y_train)
print(
    "Правильность на тестовом наборе для 1-NN: {:.2f}".format(
        knn.score(X_test, y_test)
    )
)


# Иллюстрация PCA с отбеливанием
mglearn.plots.plot_pca_whitening()
plt.show()


# PCA оставляет 100 компонент вместо всех пикселей
pca_faces = PCA(n_components=100, whiten=True, random_state=0).fit(X_train)
X_train_pca = pca_faces.transform(X_train)
X_test_pca = pca_faces.transform(X_test)
print("Обучающие данные после PCA: {}".format(X_train_pca.shape))

knn = KNeighborsClassifier(n_neighbors=1)
knn.fit(X_train_pca, y_train)
print(
    "Правильность на тестовом наборе после PCA: {:.2f}".format(
        knn.score(X_test_pca, y_test)
    )
)
print("Форма pca.components_: {}".format(pca_faces.components_.shape))


# Сравнение исходных и восстановленных после PCA изображений лиц
mglearn.plots.plot_pca_faces(X_train, X_test, image_shape)
plt.show()


# Первые две главные компоненты набора лиц
mglearn.discrete_scatter(X_train_pca[:, 0], X_train_pca[:, 1], y_train)
plt.xlabel("Первая главная компонента")
plt.ylabel("Вторая главная компонента")
plt.show()
