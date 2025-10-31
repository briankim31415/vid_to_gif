# Video to GIF Converter

A Python script that converts video files to GIF format with configurable parameters for frame sampling and timing.

## Features

-   **Configurable frame sampling**: Control how often frames are extracted from the video
-   **Adjustable GIF timing**: Set the duration for each frame in the output GIF
-   **Automatic resizing**: Resize frames to fit within specified dimensions while maintaining aspect ratio
-   **Progress tracking**: See real-time progress during conversion
-   **Error handling**: Comprehensive error checking and user-friendly messages

## Installation

1. Clone or download this repository
2. Install the required dependencies:

```bash
pip install -r requirements.txt
```

### Dependencies

-   `opencv-python`: For video processing and frame extraction
-   `Pillow`: For GIF creation and image manipulation
-   `numpy`: For array operations

## Usage

### Basic Usage

```bash
python video_to_gif.py input_video.mp4 output.gif
```

### Advanced Usage with Custom Parameters

```bash
python video_to_gif.py input_video.mp4 output.gif \
    --frame_interval 0.2 \
    --gif_duration 0.1 \
    --max_width 320 \
    --max_height 240
```

## Parameters

### Required Parameters

-   `input_video`: Path to the input video file
-   `output_gif`: Path for the output GIF file

### Optional Parameters

-   `--frame_interval`: Time interval between frames to extract from video (in seconds, default: 0.1)
-   `--gif_duration`: Duration for each frame in the GIF (in seconds, default: 0.1)
-   `--max_width`: Maximum width for resized frames (default: 480)
-   `--max_height`: Maximum height for resized frames (default: 360)

## Examples

### Example 1: Basic Conversion

Convert a video to GIF with default settings:

```bash
python video_to_gif.py my_video.mp4 my_gif.gif
```

### Example 2: Slower Frame Sampling

Extract frames every 0.5 seconds (slower sampling):

```bash
python video_to_gif.py my_video.mp4 my_gif.gif --frame_interval 0.5
```

### Example 3: Faster GIF Playback

Make the GIF play faster by reducing frame duration:

```bash
python video_to_gif.py my_video.mp4 my_gif.gif --gif_duration 0.05
```

### Example 4: Smaller Output Size

Create a smaller GIF by reducing dimensions:

```bash
python video_to_gif.py my_video.mp4 my_gif.gif --max_width 320 --max_height 240
```

### Example 5: Custom Timing

Combine custom frame sampling and GIF timing:

```bash
python video_to_gif.py my_video.mp4 my_gif.gif \
    --frame_interval 0.2 \
    --gif_duration 0.15
```

## How It Works

1. **Frame Extraction**: The script reads the video file and extracts frames at specified time intervals
2. **Resizing**: Frames are resized to fit within the specified dimensions while maintaining aspect ratio
3. **GIF Creation**: The frames are converted to GIF format with the specified timing

## Tips for Best Results

-   **Frame Interval**: Smaller values (0.05-0.1s) create smoother GIFs but larger file sizes
-   **GIF Duration**: Smaller values (0.05-0.1s) create faster-playing GIFs
-   **Dimensions**: Smaller dimensions reduce file size but may lose quality
-   **Video Length**: Very long videos will create large GIFs; consider trimming your video first

## Supported Video Formats

The script supports all video formats that OpenCV can read, including:

-   MP4
-   AVI
-   MOV
-   MKV
-   And many others

## Troubleshooting

### Common Issues

1. **"Video file not found"**: Check that the input video path is correct
2. **"Could not open video file"**: The video format might not be supported or the file might be corrupted
3. **Large file sizes**: Try increasing the frame interval or reducing dimensions
4. **Poor quality**: Try reducing the frame interval for smoother motion

### Performance Notes

-   Processing time depends on video length, frame interval, and output dimensions
-   Larger videos with smaller frame intervals will take longer to process
-   The script shows progress updates during conversion

## License

This script is provided as-is for educational and personal use.
