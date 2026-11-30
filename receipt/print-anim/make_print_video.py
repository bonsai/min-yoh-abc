# レシート印刷アニメーション（Python版）
# receipt PNG を上から段々と「印刷」していく動画。文字は焼き込み（正は .rl と Canva）
import subprocess, random, os
from PIL import Image, ImageDraw

SRC = 'minyo-abc-vol1-receipt.png'
OUT = 'print-anim/receipt-print.mp4'
W, H = 768, 1152
FPS = 24
PRINT_SEC = 26
HOLD_SEC = 2
PAPER_TOP = 64      # 紙が出てくる口の位置
FOLLOW = 860        # 印字ラインがこの高さまで来たら紙を送る

img = Image.open(SRC).convert('RGB')
IW, IH = img.size
BG = (36, 26, 18)

frames_print = FPS * PRINT_SEC
total = frames_print + FPS * HOLD_SEC

cmd = ['ffmpeg', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24',
       '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
       '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '20',
       '-movflags', '+faststart', OUT]
proc = subprocess.Popen(cmd, stdin=subprocess.PIPE,
                        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
random.seed(27)
for f in range(total):
    if f < frames_print:
        raw = IH * (f / frames_print)
        reveal = int(raw // 16) * 16          # 行送り風の段差
    else:
        reveal = IH
    scroll = max(0, reveal - FOLLOW)
    frame = Image.new('RGB', (W, H), BG)
    d = ImageDraw.Draw(frame)
    if reveal > 0:
        jx = random.choice([-1, 0, 0, 1])      # 印刷の微振動
        part = img.crop((0, scroll, IW, reveal))
        frame.paste(part, (jx, PAPER_TOP))
        line_y = PAPER_TOP + (reveal - scroll)
        # 印字ヘッドのバーと影
        d.rectangle([0, line_y, W, line_y + 5], fill=(20, 16, 12))
        d.rectangle([0, line_y + 5, W, line_y + 26], fill=(28, 21, 15))
    # プリンタ本体（上部）
    d.rounded_rectangle([6, 6, W - 6, PAPER_TOP + 4], 12, fill=(62, 62, 68))
    d.rectangle([20, PAPER_TOP - 16, W - 20, PAPER_TOP - 4], fill=(10, 10, 12))
    proc.stdin.write(frame.tobytes())
proc.stdin.close()
proc.wait()
print('written', OUT, os.path.getsize(OUT))
