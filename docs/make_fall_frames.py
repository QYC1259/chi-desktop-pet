"""生成下落姿势两帧（v8.7.9）：以 jump（双臂上举、腿微弯）为底，
把两侧长发下段向上托（头发被风托起的飘感）、裙摆轻微上扬，
再整图小角度左右摆，像小降落伞一样晃着缓降。
fall1 向左摆、fall2 向右摆，运行时交替。地面线对齐源图 472。"""
import os
import numpy as np
from PIL import Image, ImageDraw

SRC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
jump = Image.open(os.path.join(SRC, "chi_jump.png")).convert("RGBA")


def uplift(img, hair=20.0, hem=8.0):
    """把下半部像素向上映射：两侧长发托得高、中间裙摆托得低。"""
    arr = np.asarray(img).astype(np.float32)
    h, w = arr.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    side = np.clip((np.abs(xx - 240) - 70) / 150.0, 0, 1)      # 两侧头发区
    depth = np.clip((yy - 230) / 240.0, 0, 1) ** 1.3            # 越靠下托越多
    shift = depth * (hair * side + hem * (1 - side) *
                     np.clip((yy - 340) / 120.0, 0, 1))
    src_y = np.clip(yy + shift, 0, h - 1)
    y0 = np.floor(src_y).astype(int)
    y1 = np.minimum(y0 + 1, h - 1)
    t = (src_y - y0)[..., None]
    xi = xx.astype(int)
    out = arr[y0, xi] * (1 - t) + arr[y1, xi] * t
    # 托起后底部空出来的行不能残留：shift>0 区域的源图底部以下清掉
    out[yy > 472 - shift] = 0
    return Image.fromarray(np.clip(out, 0, 255).astype("uint8"))


def bbox(img):
    a = np.asarray(img)[:, :, 3] > 10
    ys, xs = np.where(a)
    return (xs.min() + xs.max()) / 2, int(ys.max())


def make(angle, hair):
    img = uplift(jump, hair=hair)
    img = img.rotate(angle, center=(240, 300), resample=Image.BICUBIC)
    # 底边对齐 472（与 jump 一致，pose_draw_xy 再统一到地面线）
    _, bottom = bbox(img)
    dy = 472 - bottom
    if dy:
        out = Image.new("RGBA", (480, 480), (0, 0, 0, 0))
        out.alpha_composite(img, (0, dy))
        img = out
    return img


FRAMES = {"fall1": (-2.6, 22.0), "fall2": (2.6, 15.0)}
if __name__ == "__main__":
    sheet = Image.new("RGB", (480 * 2, 480), (255, 240, 245))
    for i, (name, (angle, hair)) in enumerate(FRAMES.items()):
        img = make(angle, hair)
        img.save(os.path.join(SRC, f"chi_{name}.png"))
        img.transpose(Image.FLIP_LEFT_RIGHT).save(
            os.path.join(SRC, f"chi_{name}_flip.png"))
        cx, bottom = bbox(img)
        print(name, "cx", cx, "bottom", bottom)
        sheet.paste(img, (i * 480, 0), img)
        d = ImageDraw.Draw(sheet)
        d.line([(i * 480, 473), (i * 480 + 480, 473)], fill=(255, 0, 0), width=2)
    sheet.save("/tmp/chi-fall-frames-preview.png")
    print("preview /tmp/chi-fall-frames-preview.png")
