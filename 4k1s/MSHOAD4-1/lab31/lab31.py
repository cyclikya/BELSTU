import matplotlib.pyplot as plt
import mglearn
import numpy as np
from sklearn.datasets import fetch_lfw_people, load_digits
from sklearn.decomposition import NMF, PCA
from sklearn.manifold import TSNE
from sklearn.model_selection import train_test_split


# Иллюстрация принципа факторизации неотрицательных матриц
mglearn.plots.plot_nmf_illustration()
plt.show()


# Подготовка набора изображений лиц так же, как в лабораторной №30
people = fetch_lfw_people(min_faces_per_person=20, resize=0.7)
image_shape = people.images[0].shape

mask = np.zeros(people.target.shape, dtype=bool)
for target in np.unique(people.target):
    mask[np.where(people.target == target)[0][:50]] = True

X_people = people.data[mask] / 255.0
y_people = people.target[mask]
X_train, X_test, y_train, y_test = train_test_split(
    X_people,
    y_people,
    stratify=y_people,
    random_state=0,
)


# Выделяем 15 неотрицательных компонент изображений лиц
nmf_faces = NMF(n_components=15, random_state=0, max_iter=1000)
nmf_faces.fit(X_train)
X_train_nmf = nmf_faces.transform(X_train)
X_test_nmf = nmf_faces.transform(X_test)

fig, axes = plt.subplots(
    3,
    5,
    figsize=(15, 12),
    subplot_kw={"xticks": (), "yticks": ()},
)
for i, (component, axis) in enumerate(zip(nmf_faces.components_, axes.ravel())):
    axis.imshow(component.reshape(image_shape), cmap="viridis")
    axis.set_title("{}. component".format(i))
plt.show()


# Лица, в которых сильнее всего выражена компонента №3
component_number = 3
indices = np.argsort(X_train_nmf[:, component_number])[::-1]
fig, axes = plt.subplots(
    2,
    5,
    figsize=(15, 8),
    subplot_kw={"xticks": (), "yticks": ()},
)
for index, axis in zip(indices, axes.ravel()):
    axis.imshow(X_train[index].reshape(image_shape), cmap="gray")
plt.show()


# Лица, в которых сильнее всего выражена компонента №7
component_number = 7
indices = np.argsort(X_train_nmf[:, component_number])[::-1]
fig, axes = plt.subplots(
    2,
    5,
    figsize=(15, 8),
    subplot_kw={"xticks": (), "yticks": ()},
)
for index, axis in zip(indices, axes.ravel()):
    axis.imshow(X_train[index].reshape(image_shape), cmap="gray")
plt.show()


# Восстановление смешанных сигналов с помощью NMF и PCA
S = mglearn.datasets.make_signals()
plt.figure(figsize=(6, 1))
plt.plot(S, "-")
plt.xlabel("Время")
plt.ylabel("Сигнал")
plt.show()

A = np.random.RandomState(0).uniform(size=(100, 3))
X = np.dot(S, A.T)
print("Форма измерений: {}".format(X.shape))

nmf_signals = NMF(n_components=3, random_state=42, max_iter=1000)
S_nmf = nmf_signals.fit_transform(X)
print("Форма восстановленного сигнала: {}".format(S_nmf.shape))

pca_signals = PCA(n_components=3)
S_pca = pca_signals.fit_transform(X)

models = [X, S, S_nmf, S_pca]
names = [
    "Наблюдения (первые три измерения)",
    "Фактические источники",
    "Сигналы, восстановленные NMF",
    "Сигналы, восстановленные PCA",
]
fig, axes = plt.subplots(
    4,
    figsize=(8, 4),
    gridspec_kw={"hspace": 0.5},
    subplot_kw={"xticks": (), "yticks": ()},
)
for model, name, axis in zip(models, names, axes):
    axis.set_title(name)
    axis.plot(model[:, :3], "-")
plt.show()


# Набор изображений рукописных цифр
digits = load_digits()
fig, axes = plt.subplots(
    2,
    5,
    figsize=(10, 5),
    subplot_kw={"xticks": (), "yticks": ()},
)
for axis, image in zip(axes.ravel(), digits.images):
    axis.imshow(image, cmap="gray")
plt.show()


# Представление цифр двумя компонентами PCA
pca_digits = PCA(n_components=2)
digits_pca = pca_digits.fit_transform(digits.data)

colors = [
    "#476A2A", "#7851B8", "#BD3430", "#4A2D4E", "#875525",
    "#A83683", "#4E655E", "#853541", "#3A3120", "#535D8E",
]

plt.figure(figsize=(10, 10))
plt.xlim(digits_pca[:, 0].min(), digits_pca[:, 0].max())
plt.ylim(digits_pca[:, 1].min(), digits_pca[:, 1].max())
for i in range(len(digits.data)):
    plt.text(
        digits_pca[i, 0],
        digits_pca[i, 1],
        str(digits.target[i]),
        color=colors[digits.target[i]],
        fontdict={"weight": "bold", "size": 9},
    )
plt.xlabel("Первая главная компонента")
plt.ylabel("Вторая главная компонента")
plt.show()


# Нелинейное двумерное представление цифр с помощью t-SNE
# Явно задаем старые значения по умолчанию из версии методички.
tsne = TSNE(random_state=42, init="random", learning_rate=200.0)
digits_tsne = tsne.fit_transform(digits.data)

plt.figure(figsize=(10, 10))
plt.xlim(digits_tsne[:, 0].min(), digits_tsne[:, 0].max() + 1)
plt.ylim(digits_tsne[:, 1].min(), digits_tsne[:, 1].max() + 1)
for i in range(len(digits.data)):
    plt.text(
        digits_tsne[i, 0],
        digits_tsne[i, 1],
        str(digits.target[i]),
        color=colors[digits.target[i]],
        fontdict={"weight": "bold", "size": 9},
    )
plt.xlabel("t-SNE признак 0")
plt.ylabel("t-SNE признак 1")
plt.show()
