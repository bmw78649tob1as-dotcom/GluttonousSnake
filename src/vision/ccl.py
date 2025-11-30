import numpy as np
from collections import deque


def connected_components(mask):
    h, w = mask.shape
    labels = np.zeros((h, w), dtype=np.int32)

    visited = np.zeros((h, w), dtype=bool)

    stats = []
    centroids = []

    label_id = 1

    for y in range(h):
        for x in range(w):
            if mask[y, x] == 0:
                continue
            if visited[y, x]:
                continue

            q = deque()
            q.append((y, x))
            visited[y, x] = True
            labels[y, x] = label_id

            min_x = x
            max_x = x
            min_y = y
            max_y = y
            area = 0
            sum_x = 0.0
            sum_y = 0.0

            while q:
                cy, cx = q.popleft()

                area += 1
                sum_x += cx
                sum_y += cy

                if cx < min_x:
                    min_x = cx
                if cx > max_x:
                    max_x = cx
                if cy < min_y:
                    min_y = cy
                if cy > max_y:
                    max_y = cy

                for ny, nx in ((cy - 1, cx), (cy + 1, cx), (cy, cx - 1), (cy, cx + 1)):
                    if ny < 0 or ny >= h or nx < 0 or nx >= w:
                        continue
                    if mask[ny, nx] == 0:
                        continue
                    if visited[ny, nx]:
                        continue
                    visited[ny, nx] = True
                    labels[ny, nx] = label_id
                    q.append((ny, nx))

            x0 = min_x
            y0 = min_y
            bw = max_x - min_x + 1
            bh = max_y - min_y + 1

            stats.append([x0, y0, bw, bh, area])
            centroids.append([sum_x / area, sum_y / area])

            label_id += 1

    num_labels = label_id

    stats_arr = np.zeros((num_labels, 5), dtype=np.int32)
    centroids_arr = np.zeros((num_labels, 2), dtype=np.float32)

    for i in range(1, num_labels):
        stats_arr[i] = stats[i - 1]
        centroids_arr[i] = centroids[i - 1]

    return num_labels, labels, stats_arr, centroids_arr
