# Implementation of the kNN algorithm (the most basic version) for classification

import math


def get_euclidean_distance(a, b):
    """
    Compute the Euclidean distance between two points.
    
    """

    sum_sq = 0

    for i in range(len(a)):
        sum_sq += (a[i] - b[i]) ** 2

    return math.sqrt(sum_sq)


def knn_predict(train_data, train_labels, new_point, k):
    """
    Predict the class of new_point:
        -> Compute the distance from new_point to every training example.
        -> Select the k nearest ones.
        -> Majority voting - the most common class among them wins.
    There is no training - all the work is done here, when a new point arrives (lazy learning).

    """

    # 1) Compute the Euclidean distance from the new point to every training example:
    distances = []

    for i in range(len(train_data)):
        distance = get_euclidean_distance(train_data[i], new_point)
        distances.append((distance, train_labels[i]))

    # 2) Sort by distance and take the k nearest neighbours:
    # (sort is stable - on equal distance the point that is earlier in the data wins)
    distances.sort(key=lambda x: x[0])
    k_nearest = distances[:k]

    # 3) Count the votes of the k nearest neighbours:
    votes = {}

    for _, label in k_nearest:
        votes[label] = votes.get(label, 0) + 1

    # 4) The class with the most votes wins:
    # (on equal votes - the class of the nearest neighbour)
    return max(votes, key=votes.get)


def main():
    train_data = [[1, 2], [2, 3], [3, 4], [6, 7], [7, 8]]
    train_labels = ["A", "A", "A", "B", "B"]

    new_point = [4, 5]

    for k in [3, 5, 1]:
        prediction = knn_predict(train_data, train_labels, new_point, k)
        print(f"K = {k}: {new_point} -> {prediction}")


if __name__ == "__main__":
    main()
