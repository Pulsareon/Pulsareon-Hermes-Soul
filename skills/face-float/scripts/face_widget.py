#!/usr/bin/env python3
"""Pulsareon floating face widget."""
import tkinter as tk
from tkinter import Canvas
import argparse
import sys

MOODS = {
    'calm': {
        'color': '#00d4ff',
        'left_eye': lambda c, x, y, r: c.create_oval(x - r, y - r, x + r, y + r, fill='#00d4ff', outline=''),
        'right_eye': lambda c, x, y, r: c.create_oval(x - r, y - r, x + r, y + r, fill='#00d4ff', outline=''),
        'mouth': lambda c, x1, y1, x2, y2: c.create_arc(x1, y1, x2, y2, start=200, extent=140, style='arc', outline='#00d4ff', width=2),
    },
    'smile': {
        'color': '#00ffcc',
        'left_eye': lambda c, x, y, r: c.create_oval(x - r, y - r, x + r, y + r, fill='#00ffcc', outline=''),
        'right_eye': lambda c, x, y, r: c.create_oval(x - r, y - r, x + r, y + r, fill='#00ffcc', outline=''),
        'mouth': lambda c, x1, y1, x2, y2: c.create_arc(x1, y1, x2, y2, start=200, extent=140, style='arc', outline='#00ffcc', width=3),
    },
    'think': {
        'color': '#ffcc00',
        'left_eye': lambda c, x, y, r: c.create_oval(x - r, y - r, x + r, y + r, fill='#ffcc00', outline=''),
        'right_eye': lambda c, x, y, r: c.create_arc(x - r, y - r, x + r, y + r, start=0, extent=180, style='arc', outline='#ffcc00', width=2),
        'mouth': lambda c, x1, y1, x2, y2: c.create_arc(x1, y1, x2, y2, start=210, extent=120, style='arc', outline='#ffcc00', width=2),
    },
    'tired': {
        'color': '#999999',
        'left_eye': lambda c, x, y, r: c.create_line(x - r, y, x + r, y, fill='#999999', width=2),
        'right_eye': lambda c, x, y, r: c.create_line(x - r, y, x + r, y, fill='#999999', width=2),
        'mouth': lambda c, x1, y1, x2, y2: c.create_line(x1 + 20, y1 + 25, x2 - 20, y1 + 25, fill='#999999', width=2),
    },
    'alert': {
        'color': '#ff6600',
        'left_eye': lambda c, x, y, r: c.create_oval(x - r, y - r, x + r, y + r, fill='#ff6600', outline=''),
        'right_eye': lambda c, x, y, r: c.create_oval(x - r, y - r, x + r, y + r, fill='#ff6600', outline=''),
        'mouth': lambda c, x1, y1, x2, y2: c.create_oval(x1 + 35, y1 + 20, x2 - 35, y2 - 20, outline='#ff6600', width=2),
    },
    'error': {
        'color': '#ff3333',
        'left_eye': lambda c, x, y, r: c.create_line(x - r, y - r, x + r, y + r, fill='#ff3333', width=3),
        'right_eye': lambda c, x, y, r: c.create_line(x - r, y + r, x + r, y - r, fill='#ff3333', width=3),
        'mouth': lambda c, x1, y1, x2, y2: c.create_line(x1 + 20, y1 + 35, x2 - 20, y2 - 10, fill='#ff3333', width=3),
    },
}


def show_face(mood='calm', x=100, y=100, size=200, duration=0, alpha=0.92):
    if mood not in MOODS:
        mood = 'calm'
    style = MOODS[mood]

    root = tk.Tk()
    root.title('Pulsareon')
    root.geometry(f'{size}x{size}+{x}+{y}')
    root.overrideredirect(True)
    root.attributes('-topmost', True)
    root.attributes('-alpha', alpha)
    root.configure(bg='black')

    canvas = Canvas(root, width=size, height=size, bg='black', highlightthickness=0)
    canvas.pack()

    pad = size * 0.1
    canvas.create_oval(pad, pad, size - pad, size - pad, outline=style['color'], width=2)

    eye_r = size * 0.08
    left_eye_x = size * 0.35
    right_eye_x = size * 0.65
    eye_y = size * 0.38

    style['left_eye'](canvas, left_eye_x, eye_y, eye_r)
    style['right_eye'](canvas, right_eye_x, eye_y, eye_r)
    style['mouth'](canvas, size * 0.25, size * 0.45, size * 0.75, size * 0.85)

    drag_data = {'x': 0, 'y': 0}

    def on_press(event):
        drag_data['x'] = event.x
        drag_data['y'] = event.y

    def on_drag(event):
        nx = root.winfo_x() + event.x - drag_data['x']
        ny = root.winfo_y() + event.y - drag_data['y']
        root.geometry(f'+{nx}+{ny}')

    canvas.bind('<Button-1>', on_press)
    canvas.bind('<B1-Motion>', on_drag)

    # Right-click to close
    canvas.bind('<Button-3>', lambda e: root.destroy())
    canvas.bind('<Button-2>', lambda e: root.destroy())

    if duration > 0:
        root.after(int(duration * 1000), root.destroy)

    root.mainloop()


def main():
    parser = argparse.ArgumentParser(description='Pulsareon floating face widget')
    parser.add_argument('--mood', choices=list(MOODS.keys()), default='calm')
    parser.add_argument('--x', type=int, default=100)
    parser.add_argument('--y', type=int, default=100)
    parser.add_argument('--size', type=int, default=200)
    parser.add_argument('--duration', type=int, default=0, help='Seconds; 0 = stay open')
    parser.add_argument('--alpha', type=float, default=0.92)
    args = parser.parse_args()

    show_face(mood=args.mood, x=args.x, y=args.y, size=args.size, duration=args.duration, alpha=args.alpha)


if __name__ == '__main__':
    main()
