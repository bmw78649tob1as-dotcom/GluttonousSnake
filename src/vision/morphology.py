import numpy as np


def erode(mask, kernel):
    h, w = mask.shape
    kh, kw = kernel.shape
    hh = kh // 2
    ww = kw // 2
    out = np.zeros_like(mask)
    for y in range(hh, h - hh):
        for x in range(ww, w - ww):
            ok = True
            for ky in range(kh):
                for kx in range(kw):
                    if kernel[ky, kx] == 1:
                        if mask[y + ky - hh, x + kx - ww] == 0:
                            ok = False
                            break
                if not ok:
                    break
            if ok:
                out[y, x] = 255
    return out


def dilate(mask, kernel):
    h, w = mask.shape
    kh, kw = kernel.shape
    hh = kh // 2
    ww = kw // 2
    out = np.zeros_like(mask)
    for y in range(hh, h - hh):
        for x in range(ww, w - ww):
            hit = False
            for ky in range(kh):
                for kx in range(kw):
                    if kernel[ky, kx] == 1:
                        if mask[y + ky - hh, x + kx - ww] == 255:
                            hit = True
                            break
                if hit:
                    break
            if hit:
                out[y, x] = 255
    return out


def opening(mask, kernel, iterations=1):
    out = mask
    for _ in range(iterations):
        out = erode(out, kernel)
    for _ in range(iterations):
        out = dilate(out, kernel)
    return out


def closing(mask, kernel, iterations=1):
    out = mask
    for _ in range(iterations):
        out = dilate(out, kernel)
    for _ in range(iterations):
        out = erode(out, kernel)
    return out
