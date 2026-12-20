# OUTCAST reel kit

Code-only reel maker (no AI video generation).

## Install
```
pip install numpy pillow opencv-python-headless imageio-ffmpeg   # in a venv if pip refuses
apt-get install -y fonts-inter                                   # optional
```

## Usage
```
python3 reel.py examples.json 1a out.mp4        # render one reel (1080x1920, 30 fps)
python3 reel.py examples.json 4b out.png 2.5    # one still at 2.5 s
```
