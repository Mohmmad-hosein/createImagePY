#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════════════════════╗
║          🎨 ArtForge - ابزار تولید تصویر حرفه‌ای            ║
║          Professional Image Generator Tool                   ║
║          Version 2.0                                         ║
╚══════════════════════════════════════════════════════════════╝

ابزار تولید تصاویر هنری با کیفیت بالا با الگوریتم‌های متنوع
"""

import math
import random
import colorsys
import argparse
import sys
import os
from pathlib import Path

try:
    from PIL import Image, ImageDraw, ImageFilter, ImageFont
except ImportError:
    print("❌ کتابخانه Pillow نصب نیست!")
    print("   لطفاً با دستور زیر نصب کنید:")
    print("   pip install Pillow")
    sys.exit(1)


# ═══════════════════════════════════════════════════════════
#  پالت‌های رنگی از پیش تعریف شده
# ═══════════════════════════════════════════════════════════

COLOR_PALETTES = {
    "sunset": [(255, 94, 77), (255, 154, 0), (255, 206, 86), (200, 80, 180), (100, 50, 150)],
    "ocean": [(0, 48, 73), (0, 119, 182), (0, 180, 216), (144, 224, 239), (202, 240, 248)],
    "forest": [(27, 67, 50), (46, 125, 50), (102, 187, 106), (165, 214, 167), (200, 230, 201)],
    "fire": [(255, 0, 0), (255, 87, 34), (255, 152, 0), (255, 193, 7), (255, 235, 59)],
    "galaxy": [(10, 0, 40), (30, 0, 100), (80, 0, 180), (150, 50, 255), (200, 100, 255)],
    "neon": [(255, 0, 255), (0, 255, 255), (255, 255, 0), (0, 255, 0), (255, 100, 0)],
    "pastel": [(255, 179, 186), (255, 223, 186), (255, 255, 186), (186, 255, 201), (186, 225, 255)],
    "mono": [(0, 0, 0), (50, 50, 50), (100, 100, 100), (180, 180, 180), (255, 255, 255)],
    "autumn": [(139, 69, 19), (205, 92, 0), (218, 165, 32), (184, 134, 11), (128, 0, 0)],
    "ice": [(200, 230, 255), (150, 200, 255), (100, 170, 240), (50, 120, 200), (20, 60, 150)],
    "candy": [(255, 105, 180), (255, 182, 193), (176, 224, 230), (152, 251, 152), (255, 218, 185)],
    "midnight": [(10, 10, 40), (20, 20, 80), (40, 40, 120), (80, 60, 160), (120, 80, 200)],
}


# ═══════════════════════════════════════════════════════════
#  توابع کمکی
# ═══════════════════════════════════════════════════════════

def lerp_color(color1, color2, t):
    """درج‌یابی خطی بین دو رنگ"""
    return tuple(int(c1 + (c2 - c1) * t) for c1, c2 in zip(color1, color2))


def get_gradient_color(palette, t):
    """دریافت رنگ از گرادیانت پالت"""
    t = max(0, min(1, t))
    n = len(palette) - 1
    idx = t * n
    i = int(idx)
    frac = idx - i
    if i >= n:
        return palette[-1]
    return lerp_color(palette[i], palette[i + 1], frac)


def hsl_to_rgb(h, s, l):
    """تبدیل HSL به RGB"""
    r, g, b = colorsys.hls_to_rgb(h / 360, l, s)
    return (int(r * 255), int(g * 255), int(b * 255))


def noise_2d(x, y, seed=0):
    """نویز ساده دوبعدی"""
    n = int(x) * 374761393 + int(y) * 668265263 + seed * 1274126177
    n = (n ^ (n >> 13)) * 1274126177
    n = n ^ (n >> 16)
    return (n & 0x7fffffff) / 0x7fffffff


def smooth_noise(x, y, seed=0):
    """نویز نرم‌شده دوبعدی"""
    ix, iy = int(x), int(y)
    fx, fy = x - ix, y - iy
    fx = fx * fx * (3 - 2 * fx)
    fy = fy * fy * (3 - 2 * fy)

    n00 = noise_2d(ix, iy, seed)
    n10 = noise_2d(ix + 1, iy, seed)
    n01 = noise_2d(ix, iy + 1, seed)
    n11 = noise_2d(ix + 1, iy + 1, seed)

    nx0 = n00 * (1 - fx) + n10 * fx
    nx1 = n01 * (1 - fx) + n11 * fx
    return nx0 * (1 - fy) + nx1 * fy


def fbm_noise(x, y, octaves=6, seed=0):
    """نویز FBM (Fractal Brownian Motion)"""
    value = 0
    amplitude = 0.5
    frequency = 1.0
    for _ in range(octaves):
        value += amplitude * smooth_noise(x * frequency, y * frequency, seed)
        amplitude *= 0.5
        frequency *= 2.0
    return value


# ═══════════════════════════════════════════════════════════
#  کلاس‌های تولید تصویر
# ═══════════════════════════════════════════════════════════

class MandalaGenerator:
    """🔮 تولید تصویر ماندالا (Mandala)"""

    def __init__(self, width, height, palette, complexity=8, layers=5, seed=None):
        self.width = width
        self.height = height
        self.palette = palette
        self.complexity = complexity
        self.layers = layers
        self.seed = seed or random.randint(0, 999999)
        random.seed(self.seed)

    def generate(self):
        img = Image.new('RGB', (self.width, self.height), (0, 0, 0))
        draw = ImageDraw.Draw(img)
        cx, cy = self.width // 2, self.height // 2
        max_radius = min(cx, cy) - 20

        for layer in range(self.layers):
            radius = max_radius * (layer + 1) / self.layers
            segments = self.complexity * (layer + 1)

            for seg in range(segments):
                angle = 2 * math.pi * seg / segments
                t = layer / self.layers
                color = get_gradient_color(self.palette, t + random.uniform(-0.1, 0.1))

                # رسم گلبرگ‌ها
                for petal in range(3):
                    petal_angle = angle + petal * 0.1
                    x1 = cx + int(radius * 0.3 * math.cos(petal_angle))
                    y1 = cy + int(radius * 0.3 * math.sin(petal_angle))
                    x2 = cx + int(radius * math.cos(petal_angle + 0.1))
                    y2 = cy + int(radius * math.sin(petal_angle + 0.1))
                    x3 = cx + int(radius * math.cos(petal_angle - 0.1))
                    y3 = cy + int(radius * math.sin(petal_angle - 0.1))

                    draw.polygon([(x1, y1), (x2, y2), (x3, y3)], fill=color)

            # رسم دایره‌های تزئینی
            for seg in range(segments):
                angle = 2 * math.pi * seg / segments
                t = (layer + 0.5) / self.layers
                color = get_gradient_color(self.palette, t)
                dot_r = max(2, int(radius * 0.03))
                dx = cx + int(radius * 0.65 * math.cos(angle))
                dy = cy + int(radius * 0.65 * math.sin(angle))
                draw.ellipse([dx - dot_r, dy - dot_r, dx + dot_r, dy + dot_r], fill=color)

        # مرکز ماندالا
        for r in range(max_radius // 8, 0, -2):
            t = r / (max_radius // 8)
            color = get_gradient_color(self.palette, 1 - t)
            draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color)

        return img


class FractalGenerator:
    """🌀 تولید فراکتال (Mandelbrot / Julia)"""

    def __init__(self, width, height, palette, fractal_type="mandelbrot",
                 max_iter=200, zoom=1.0, center_x=-0.5, center_y=0.0, seed=None):
        self.width = width
        self.height = height
        self.palette = palette
        self.fractal_type = fractal_type
        self.max_iter = max_iter
        self.zoom = zoom
        self.center_x = center_x
        self.center_y = center_y
        self.seed = seed or random.randint(0, 999999)
        if fractal_type == "julia":
            random.seed(self.seed)
            self.julia_c = complex(random.uniform(-1, 1), random.uniform(-1, 1))

    def generate(self):
        img = Image.new('RGB', (self.width, self.height))
        pixels = img.load()

        aspect = self.width / self.height
        scale = 3.0 / (self.zoom * self.height)

        for py in range(self.height):
            for px in range(self.width):
                x0 = self.center_x + (px - self.width / 2) * scale * aspect
                y0 = self.center_y + (py - self.height / 2) * scale

                if self.fractal_type == "mandelbrot":
                    x, y = 0.0, 0.0
                    cx, cy = x0, y0
                else:
                    x, y = x0, y0
                    cx, cy = self.julia_c.real, self.julia_c.imag

                iteration = 0
                while x * x + y * y <= 4 and iteration < self.max_iter:
                    x_temp = x * x - y * y + cx
                    y = 2 * x * y + cy
                    x = x_temp
                    iteration += 1

                if iteration == self.max_iter:
                    pixels[px, py] = (0, 0, 0)
                else:
                    # رنگ‌آمیزی نرم
                    smooth_iter = iteration + 1 - math.log(math.log(math.sqrt(x * x + y * y))) / math.log(2)
                    t = (smooth_iter % 50) / 50
                    color = get_gradient_color(self.palette, t)
                    pixels[px, py] = color

        return img


class WaveArtGenerator:
    """🌊 تولید هنر موجی (Wave Art)"""

    def __init__(self, width, height, palette, waves=20, amplitude=50, seed=None):
        self.width = width
        self.height = height
        self.palette = palette
        self.waves = waves
        self.amplitude = amplitude
        self.seed = seed or random.randint(0, 999999)
        random.seed(self.seed)
        self.wave_params = [(random.uniform(0.005, 0.03), random.uniform(0, 2 * math.pi),
                             random.uniform(10, amplitude)) for _ in range(5)]

    def generate(self):
        img = Image.new('RGB', (self.width, self.height), (10, 10, 30))
        draw = ImageDraw.Draw(img)

        for wave_idx in range(self.waves):
            t = wave_idx / self.waves
            base_y = self.height * 0.1 + (self.height * 0.8) * t
            color = get_gradient_color(self.palette, t)

            points = []
            for x in range(0, self.width + 1, 2):
                y = base_y
                for freq, phase, amp in self.wave_params:
                    y += amp * math.sin(x * freq + phase + wave_idx * 0.5)
                points.append((x, int(y)))

            # رسم موج با پر کردن
            fill_points = points + [(self.width, self.height), (0, self.height)]
            alpha_color = tuple(max(0, min(255, c - 30)) for c in color)
            draw.polygon(fill_points, fill=alpha_color)

            # خط موج
            for i in range(len(points) - 1):
                draw.line([points[i], points[i + 1]], fill=color, width=2)

        return img


class GeometricPatternGenerator:
    """📐 تولید الگوی هندسی (Geometric Pattern)"""

    def __init__(self, width, height, palette, grid_size=10, style="triangles", seed=None):
        self.width = width
        self.height = height
        self.palette = palette
        self.grid_size = grid_size
        self.style = style
        self.seed = seed or random.randint(0, 999999)
        random.seed(self.seed)

    def generate(self):
        img = Image.new('RGB', (self.width, self.height), (20, 20, 20))
        draw = ImageDraw.Draw(img)

        cell_w = self.width / self.grid_size
        cell_h = self.height / self.grid_size

        for row in range(self.grid_size):
            for col in range(self.grid_size):
                x = col * cell_w
                y = row * cell_h
                t = math.sqrt((col / self.grid_size) ** 2 + (row / self.grid_size) ** 2) / 1.414
                color = get_gradient_color(self.palette, t + random.uniform(-0.1, 0.1))

                if self.style == "triangles":
                    # مثلث‌های تصادفی
                    if random.random() > 0.5:
                        draw.polygon([(x, y), (x + cell_w, y), (x, y + cell_h)], fill=color)
                        color2 = get_gradient_color(self.palette, t + 0.2)
                        draw.polygon([(x + cell_w, y), (x + cell_w, y + cell_h), (x, y + cell_h)], fill=color2)
                    else:
                        draw.polygon([(x, y), (x + cell_w, y), (x + cell_w, y + cell_h)], fill=color)
                        color2 = get_gradient_color(self.palette, t + 0.2)
                        draw.polygon([(x, y), (x + cell_w, y + cell_h), (x, y + cell_h)], fill=color2)

                elif self.style == "circles":
                    cx = x + cell_w / 2
                    cy = y + cell_h / 2
                    r = min(cell_w, cell_h) * random.uniform(0.2, 0.5)
                    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color)

                elif self.style == "diamonds":
                    cx = x + cell_w / 2
                    cy = y + cell_h / 2
                    r = min(cell_w, cell_h) * 0.45
                    draw.polygon([(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)], fill=color)

                elif self.style == "hexagons":
                    cx = x + cell_w / 2
                    cy = y + cell_h / 2
                    r = min(cell_w, cell_h) * 0.45
                    points = [(cx + r * math.cos(math.pi / 3 * i),
                               cy + r * math.sin(math.pi / 3 * i)) for i in range(6)]
                    draw.polygon(points, fill=color)

                elif self.style == "gradient":
                    for i in range(int(cell_h)):
                        t_local = i / cell_h
                        c = get_gradient_color(self.palette, t + t_local * 0.3)
                        draw.line([(x, y + i), (x + cell_w, y + i)], fill=c)

        return img


class NoiseArtGenerator:
    """✨ تولید هنر نویزی (Noise Art)"""

    def __init__(self, width, height, palette, scale=0.01, octaves=6, seed=None):
        self.width = width
        self.height = height
        self.palette = palette
        self.scale = scale
        self.octaves = octaves
        self.seed = seed or random.randint(0, 999999)

    def generate(self):
        img = Image.new('RGB', (self.width, self.height))
        pixels = img.load()

        for py in range(self.height):
            for px in range(self.width):
                n = fbm_noise(px * self.scale, py * self.scale, self.octaves, self.seed)
                color = get_gradient_color(self.palette, n)
                pixels[px, py] = color

        return img


class ParticleArtGenerator:
    """⭐ تولید هنر ذره‌ای (Particle Art)"""

    def __init__(self, width, height, palette, num_particles=5000, seed=None):
        self.width = width
        self.height = height
        self.palette = palette
        self.num_particles = num_particles
        self.seed = seed or random.randint(0, 999999)
        random.seed(self.seed)

    def generate(self):
        img = Image.new('RGB', (self.width, self.height), (5, 5, 15))
        draw = ImageDraw.Draw(img)
        cx, cy = self.width / 2, self.height / 2

        for _ in range(self.num_particles):
            # توزیع ذرات با الگوی مارپیچی
            t = random.uniform(0, 1)
            angle = t * 20 * math.pi + random.uniform(-0.5, 0.5)
            radius = t * min(cx, cy) * 0.9 + random.uniform(-20, 20)

            x = cx + radius * math.cos(angle)
            y = cy + radius * math.sin(angle)

            size = random.uniform(1, 4)
            color = get_gradient_color(self.palette, t)

            # درخشش
            glow_size = size * 3
            glow_color = tuple(max(0, c // 3) for c in color)
            draw.ellipse([x - glow_size, y - glow_size, x + glow_size, y + glow_size], fill=glow_color)
            draw.ellipse([x - size, y - size, x + size, y + size], fill=color)

        return img


class AbstractFlowGenerator:
    """🎭 تولید هنر انتزاعی جریان (Abstract Flow)"""

    def __init__(self, width, height, palette, num_lines=500, seed=None):
        self.width = width
        self.height = height
        self.palette = palette
        self.num_lines = num_lines
        self.seed = seed or random.randint(0, 999999)
        random.seed(self.seed)

    def _flow_field(self, x, y):
        """میدان جریان"""
        scale = 0.005
        n1 = fbm_noise(x * scale, y * scale, 4, self.seed)
        n2 = fbm_noise(x * scale + 100, y * scale + 100, 4, self.seed)
        angle = n1 * 4 * math.pi
        magnitude = n2 * 3
        return angle, magnitude

    def generate(self):
        img = Image.new('RGB', (self.width, self.height), (10, 10, 20))
        draw = ImageDraw.Draw(img)

        for line_idx in range(self.num_lines):
            x = random.uniform(0, self.width)
            y = random.uniform(0, self.height)
            t = line_idx / self.num_lines
            color = get_gradient_color(self.palette, t)

            points = [(x, y)]
            for step in range(100):
                angle, mag = self._flow_field(x, y)
                x += math.cos(angle) * mag
                y += math.sin(angle) * mag

                if x < 0 or x >= self.width or y < 0 or y >= self.height:
                    break
                points.append((x, y))

            if len(points) > 1:
                for i in range(len(points) - 1):
                    alpha = 1 - i / len(points)
                    line_color = tuple(int(c * alpha) for c in color)
                    draw.line([points[i], points[i + 1]], fill=line_color, width=1)

        return img


class PlasmaGenerator:
    """🔥 تولید افکت پلاسما (Plasma Effect)"""

    def __init__(self, width, height, palette, seed=None):
        self.width = width
        self.height = height
        self.palette = palette
        self.seed = seed or random.randint(0, 999999)
        random.seed(self.seed)
        self.p1 = random.uniform(0.01, 0.05)
        self.p2 = random.uniform(0.01, 0.05)
        self.p3 = random.uniform(0.01, 0.05)
        self.p4 = random.uniform(0.01, 0.05)

    def generate(self):
        img = Image.new('RGB', (self.width, self.height))
        pixels = img.load()

        for py in range(self.height):
            for px in range(self.width):
                v = math.sin(px * self.p1)
                v += math.sin(py * self.p2)
                v += math.sin((px + py) * self.p3)
                v += math.sin(math.sqrt(px * px + py * py) * self.p4)
                v = (v + 4) / 8  # نرمال‌سازی به [0, 1]
                color = get_gradient_color(self.palette, v)
                pixels[px, py] = color

        return img


class VoronoiGenerator:
    """💎 تولید دیاگرام ورونوی (Voronoi)"""

    def __init__(self, width, height, palette, num_points=50, seed=None):
        self.width = width
        self.height = height
        self.palette = palette
        self.num_points = num_points
        self.seed = seed or random.randint(0, 999999)
        random.seed(self.seed)
        self.points = [(random.randint(0, width), random.randint(0, height))
                       for _ in range(num_points)]

    def generate(self):
        img = Image.new('RGB', (self.width, self.height))
        pixels = img.load()

        # پیش‌محاسبه رنگ‌ها
        point_colors = [get_gradient_color(self.palette, i / self.num_points)
                        for i in range(self.num_points)]

        for py in range(self.height):
            for px in range(self.width):
                min_dist = float('inf')
                second_dist = float('inf')
                closest = 0

                for i, (p_x, p_y) in enumerate(self.points):
                    dist = (px - p_x) ** 2 + (py - p_y) ** 2
                    if dist < min_dist:
                        second_dist = min_dist
                        min_dist = dist
                        closest = i
                    elif dist < second_dist:
                        second_dist = dist

                color = point_colors[closest]
                # ایجاد لبه
                edge = math.sqrt(second_dist) - math.sqrt(min_dist)
                if edge < 3:
                    color = tuple(max(0, c - 80) for c in color)

                pixels[px, py] = color

        return img


# ═══════════════════════════════════════════════════════════
#  موتور اصلی
# ═══════════════════════════════════════════════════════════

GENERATORS = {
    "mandala": ("🔮 ماندالا", MandalaGenerator),
    "fractal": ("🌀 فراکتال", FractalGenerator),
    "wave": ("🌊 هنر موجی", WaveArtGenerator),
    "geometric": ("📐 الگوی هندسی", GeometricPatternGenerator),
    "noise": ("✨ هنر نویزی", NoiseArtGenerator),
    "particle": ("⭐ هنر ذره‌ای", ParticleArtGenerator),
    "flow": ("🎭 جریان انتزاعی", AbstractFlowGenerator),
    "plasma": ("🔥 پلاسما", PlasmaGenerator),
    "voronoi": ("💎 ورونوی", VoronoiGenerator),
}


def generate_image(style, width, height, palette_name, output_path, **kwargs):
    """تابع اصلی تولید تصویر"""

    if palette_name not in COLOR_PALETTES:
        print(f"⚠️  پالت '{palette_name}' موجود نیست. پالت‌های موجود:")
        for name in COLOR_PALETTES:
            print(f"   • {name}")
        palette_name = "sunset"

    palette = COLOR_PALETTES[palette_name]

    if style not in GENERATORS:
        print(f"⚠️  سبک '{style}' موجود نیست. سبک‌های موجود:")
        for key, (name, _) in GENERATORS.items():
            print(f"   • {key} - {name}")
        style = "mandala"

    name, gen_class = GENERATORS[style]
    print(f"\n{'═' * 55}")
    print(f"  🎨 ArtForge - در حال تولید: {name}")
    print(f"  📐 اندازه: {width}×{height}")
    print(f"  🎨 پالت: {palette_name}")
    print(f"{'═' * 55}")

    generator = gen_class(width, height, palette, **kwargs)
    img = generator.generate()

    # ذخیره
    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)

    if output.suffix.lower() in ['.jpg', '.jpeg']:
        img.save(output, 'JPEG', quality=95)
    else:
        img.save(output, 'PNG')

    file_size = output.stat().st_size / 1024
    print(f"\n  ✅ تصویر با موفقیت ذخیره شد!")
    print(f"  📁 مسیر: {output.absolute()}")
    print(f"  📦 حجم: {file_size:.1f} KB")
    print(f"{'═' * 55}\n")

    return str(output.absolute())


def batch_generate(styles, width, height, palette_name, output_dir, count=1):
    """تولید دسته‌ای تصاویر"""
    results = []
    for i in range(count):
        for style in styles:
            seed = random.randint(0, 999999)
            filename = f"{style}_{i:03d}.png"
            output_path = os.path.join(output_dir, filename)
            path = generate_image(style, width, height, palette_name, output_path, seed=seed)
            results.append(path)
    return results


# ═══════════════════════════════════════════════════════════
#  رابط خط فرمان (CLI)
# ═══════════════════════════════════════════════════════════

def main():
    parser = argparse.ArgumentParser(
        description="🎨 ArtForge - ابزار تولید تصویر حرفه‌ای",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
╔══════════════════════════════════════════════════════════╗
║  سبک‌های موجود:                                         ║
║  ─────────────────────────────────────────────────────── ║
║  mandala    🔮 ماندالا - الگوهای متقارن زیبا            ║
║  fractal    🌀 فراکتال - مندلبرو و جولیا                ║
║  wave       🌊 هنر موجی - امواج رنگارنگ                 ║
║  geometric  📐 الگوی هندسی - مثلث، دایره، لوزی          ║
║  noise      ✨ هنر نویزی - بافت‌های طبیعی                ║
║  particle   ⭐ هنر ذره‌ای - ذرات نورانی                  ║
║  flow       🎭 جریان انتزاعی - خطوط روان                ║
║  plasma     🔥 پلاسما - افکت‌های پلاسما                 ║
║  voronoi    💎 ورونوی - دیاگرام هندسی                   ║
║                                                          ║
║  پالت‌های رنگی:                                          ║
║  ─────────────────────────────────────────────────────── ║
║  sunset, ocean, forest, fire, galaxy, neon, pastel,     ║
║  mono, autumn, ice, candy, midnight                      ║
╚══════════════════════════════════════════════════════════╝

مثال‌ها:
  python image_generator.py mandala --size 1920x1080 --palette galaxy
  python image_generator.py fractal --size 2000x2000 --palette neon --zoom 10
  python image_generator.py wave --size 1920x1080 --palette ocean
  python image_generator.py geometric --style-opt style=diamonds --palette fire
  python image_generator.py noise --size 1920x1080 --palette forest --scale 0.02
  python image_generator.py flow --size 1920x1080 --palette midnight --num-lines 800
        """
    )

    parser.add_argument("style", choices=list(GENERATORS.keys()),
                        help="سبک تولید تصویر")
    parser.add_argument("--size", "-s", default="1920x1080",
                        help="اندازه تصویر (عرضxارتفاع) - پیش‌فرض: 1920x1080")
    parser.add_argument("--output", "-o", default="output.png",
                        help="مسیر فایل خروجی - پیش‌فرض: output.png")
    parser.add_argument("--palette", "-p", default="sunset",
                        choices=list(COLOR_PALETTES.keys()),
                        help="پالت رنگی")
    parser.add_argument("--seed", type=int, default=None,
                        help="سید تصادفی (برای تکرار‌پذیری)")

    # تنظیمات اختصاصی
    parser.add_argument("--zoom", type=float, default=1.0,
                        help="بزرگ‌نمایی فراکتال (فقط fractal)")
    parser.add_argument("--max-iter", type=int, default=200,
                        help="حداکثر تکرار فراکتال (فقط fractal)")
    parser.add_argument("--complexity", type=int, default=8,
                        help="پیچیدگی ماندالا (فقط mandala)")
    parser.add_argument("--layers", type=int, default=5,
                        help="تعداد لایه‌های ماندالا (فقط mandala)")
    parser.add_argument("--waves", type=int, default=20,
                        help="تعداد موج‌ها (فقط wave)")
    parser.add_argument("--grid-size", type=int, default=15,
                        help="اندازه شبکه هندسی (فقط geometric)")
    parser.add_argument("--style-opt", type=str, default=None,
                        help="تنظیمات اضافی (مثال: style=circles)")
    parser.add_argument("--scale", type=float, default=0.01,
                        help="مقیاس نویز (فقط noise)")
    parser.add_argument("--octaves", type=int, default=6,
                        help="تعداد اکتاو نویز (فقط noise)")
    parser.add_argument("--num-particles", type=int, default=5000,
                        help="تعداد ذرات (فقط particle)")
    parser.add_argument("--num-lines", type=int, default=500,
                        help="تعداد خطوط جریان (فقط flow)")
    parser.add_argument("--num-points", type=int, default=50,
                        help="تعداد نقاط ورونوی (فقط voronoi)")

    # حالت دسته‌ای
    parser.add_argument("--batch", "-b", type=int, default=0,
                        help="تعداد تصاویر برای تولید دسته‌ای")
    parser.add_argument("--batch-dir", default="batch_output",
                        help="پوشه خروجی دسته‌ای")

    # لیست کردن
    parser.add_argument("--list-styles", action="store_true",
                        help="نمایش لیست سبک‌ها")
    parser.add_argument("--list-palettes", action="store_true",
                        help="نمایش لیست پالت‌ها")

    args = parser.parse_args()

    # نمایش لیست‌ها
    if args.list_styles:
        print("\n🎨 سبک‌های موجود:")
        print("─" * 45)
        for key, (name, _) in GENERATORS.items():
            print(f"  {key:12s} │ {name}")
        print()
        return

    if args.list_palettes:
        print("\n🎨 پالت‌های رنگی:")
        print("─" * 45)
        for name, colors in COLOR_PALETTES.items():
            color_preview = " ".join([f"█" for _ in colors])
            print(f"  {name:12s} │ {color_preview}")
        print()
        return

    # تجزیه اندازه
    try:
        w, h = map(int, args.size.split('x'))
    except ValueError:
        print("❌ فرمت اندازه نامعتبر! مثال: 1920x1080")
        sys.exit(1)

    # حالت دسته‌ای
    if args.batch > 0:
        styles = [args.style]
        batch_generate(styles, w, h, args.palette, args.batch_dir, args.batch)
        print(f"\n✅ {args.batch} تصویر در پوشه '{args.batch_dir}' ذخیره شد!")
        return

    # تولید تک تصویر
    kwargs = {"seed": args.seed}

    if args.style == "fractal":
        kwargs["zoom"] = args.zoom
        kwargs["max_iter"] = args.max_iter
    elif args.style == "mandala":
        kwargs["complexity"] = args.complexity
        kwargs["layers"] = args.layers
    elif args.style == "wave":
        kwargs["waves"] = args.waves
    elif args.style == "geometric":
        kwargs["grid_size"] = args.grid_size
        if args.style_opt:
            for opt in args.style_opt.split(','):
                key, val = opt.split('=')
                kwargs[key.strip()] = val.strip()
    elif args.style == "noise":
        kwargs["scale"] = args.scale
        kwargs["octaves"] = args.octaves
    elif args.style == "particle":
        kwargs["num_particles"] = args.num_particles
    elif args.style == "flow":
        kwargs["num_lines"] = args.num_lines
    elif args.style == "voronoi":
        kwargs["num_points"] = args.num_points

    generate_image(args.style, w, h, args.palette, args.output, **kwargs)


if __name__ == "__main__":
    main()
