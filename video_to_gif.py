#!/usr/bin/env python3
"""
Video to GIF Converter

A Python script that converts video files to GIF format with configurable
parameters for frame sampling and timing.

Usage:
    python video_to_gif.py input_video.mp4 output.gif
    python video_to_gif.py input_video.mp4 output.gif --frame_interval 0.1 --gif_duration 0.1
"""

import argparse
import cv2
import numpy as np
from PIL import Image
import os
import sys
from typing import List, Tuple


def extract_frames(video_path: str, frame_interval: float) -> List[np.ndarray]:
    """
    Extract frames from video at specified intervals.
    
    Args:
        video_path: Path to the input video file
        frame_interval: Time interval between frames to extract (in seconds)
    
    Returns:
        List of frames as numpy arrays
    """
    if not os.path.exists(video_path):
        raise FileNotFoundError(f"Video file not found: {video_path}")
    
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        raise ValueError(f"Could not open video file: {video_path}")
    
    # Get video properties
    fps = cap.get(cv2.CAP_PROP_FPS)
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    duration = total_frames / fps
    
    print(f"Video properties:")
    print(f"  FPS: {fps}")
    print(f"  Total frames: {total_frames}")
    print(f"  Duration: {duration:.2f} seconds")
    print(f"  Frame interval: {frame_interval} seconds")
    
    # Calculate frame step
    frame_step = int(fps * frame_interval)
    if frame_step < 1:
        frame_step = 1
        print(f"Warning: Frame interval too small, using 1 frame step")
    
    frames = []
    frame_count = 0
    extracted_count = 0
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        # Extract frame at specified intervals
        if frame_count % frame_step == 0:
            # Convert BGR to RGB
            frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            frames.append(frame_rgb)
            extracted_count += 1
            
            if extracted_count % 10 == 0:
                print(f"Extracted {extracted_count} frames...")
        
        frame_count += 1
    
    cap.release()
    print(f"Total frames extracted: {len(frames)}")
    
    return frames


def resize_frames(frames: List[np.ndarray], max_width: int = 480, max_height: int = 360) -> List[np.ndarray]:
    """
    Resize frames to fit within specified dimensions while maintaining aspect ratio.
    
    Args:
        frames: List of frames as numpy arrays
        max_width: Maximum width for resized frames
        max_height: Maximum height for resized frames
    
    Returns:
        List of resized frames
    """
    if not frames:
        return frames
    
    # Get original dimensions
    height, width = frames[0].shape[:2]
    
    # Calculate new dimensions maintaining aspect ratio
    if width > height:
        new_width = min(width, max_width)
        new_height = int(height * (new_width / width))
    else:
        new_height = min(height, max_height)
        new_width = int(width * (new_height / height))
    
    print(f"Resizing frames from {width}x{height} to {new_width}x{new_height}")
    
    resized_frames = []
    for frame in frames:
        resized = cv2.resize(frame, (new_width, new_height), interpolation=cv2.INTER_AREA)
        resized_frames.append(resized)
    
    return resized_frames


def frames_to_gif(frames: List[np.ndarray], output_path: str, gif_duration: float = 0.1) -> None:
    """
    Convert frames to GIF format.
    
    Args:
        frames: List of frames as numpy arrays
        output_path: Path for the output GIF file
        gif_duration: Duration for each frame in the GIF (in seconds)
    """
    if not frames:
        raise ValueError("No frames provided for GIF creation")
    
    # Convert numpy arrays to PIL Images
    pil_frames = []
    for frame in frames:
        pil_image = Image.fromarray(frame)
        pil_frames.append(pil_image)
    
    print(f"Creating GIF with {len(pil_frames)} frames, {gif_duration}s per frame")
    
    # Save as GIF
    pil_frames[0].save(
        output_path,
        save_all=True,
        append_images=pil_frames[1:],
        duration=int(gif_duration * 1000),  # Convert to milliseconds
        loop=0,  # Loop indefinitely
        optimize=True
    )
    
    print(f"GIF saved to: {output_path}")


def main():
    parser = argparse.ArgumentParser(
        description="Convert video files to GIF format with configurable parameters",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python video_to_gif.py input.mp4 output.gif
  python video_to_gif.py input.mp4 output.gif --frame_interval 0.2 --gif_duration 0.1
  python video_to_gif.py input.mp4 output.gif --max_width 320 --max_height 240
        """
    )
    
    parser.add_argument("input_video", help="Path to the input video file")
    parser.add_argument("output_gif", help="Path for the output GIF file")
    parser.add_argument(
        "--frame_interval", 
        type=float, 
        default=0.1,
        help="Time interval between frames to extract from video (in seconds, default: 0.1)"
    )
    parser.add_argument(
        "--gif_duration", 
        type=float, 
        default=0.1,
        help="Duration for each frame in the GIF (in seconds, default: 0.1)"
    )
    parser.add_argument(
        "--max_width", 
        type=int, 
        default=480,
        help="Maximum width for resized frames (default: 480)"
    )
    parser.add_argument(
        "--max_height", 
        type=int, 
        default=360,
        help="Maximum height for resized frames (default: 360)"
    )
    
    args = parser.parse_args()
    
    try:
        print("Starting video to GIF conversion...")
        print(f"Input video: videos/{args.input_video}")
        print(f"Output GIF: gifs/{args.output_gif}")
        print(f"Frame interval: {args.frame_interval}s")
        print(f"GIF frame duration: {args.gif_duration}s")
        print(f"Max dimensions: {args.max_width}x{args.max_height}")
        print("-" * 50)
        
        # Extract frames from video
        frames = extract_frames(f"videos/{args.input_video}", args.frame_interval)
        
        if not frames:
            print("No frames extracted from video!")
            sys.exit(1)
        
        # Resize frames
        resized_frames = resize_frames(frames, args.max_width, args.max_height)
        
        # Create GIF
        frames_to_gif(resized_frames, f"gifs/{args.output_gif}", args.gif_duration)
        
        print("-" * 50)
        print("Conversion completed successfully!")
        
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main() 