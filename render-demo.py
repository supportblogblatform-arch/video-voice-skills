#!/usr/bin/env python3
"""Render a phone-sized MP4 with a narration and optional video background."""
import argparse
from pathlib import Path
import shutil
import subprocess


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('narration', type=Path, help='input audio file (e.g. WAV or MP3)')
    parser.add_argument('output', type=Path, help='new .mp4 output path')
    parser.add_argument('--background', type=Path, help='optional video to loop and crop')
    args = parser.parse_args()
    ffmpeg = shutil.which('ffmpeg')
    if not ffmpeg:
        parser.error('FFmpeg is not on PATH')
    if not args.narration.is_file():
        parser.error('narration file does not exist')
    if args.background and not args.background.is_file():
        parser.error('background file does not exist')
    if args.output.suffix.lower() != '.mp4':
        parser.error('output must have an .mp4 suffix')
    if args.output.exists():
        parser.error('output already exists; choose a different path')
    cmd = [ffmpeg, '-hide_banner', '-loglevel', 'error', '-nostdin', '-n']
    if args.background:
        cmd += ['-stream_loop', '-1', '-i', str(args.background.resolve())]
    else:
        cmd += ['-f', 'lavfi', '-i', 'color=c=0x203454:s=720x1280:r=30']
    cmd += ['-i', str(args.narration.resolve()), '-map', '0:v:0', '-map', '1:a:0',
            '-map_metadata', '-1', '-map_chapters', '-1',
            '-vf', 'scale=720:1280:force_original_aspect_ratio=increase,crop=720:1280,setsar=1,fps=30',
            '-c:v', 'libx264', '-preset', 'fast', '-crf', '21', '-pix_fmt', 'yuv420p',
            '-c:a', 'aac', '-b:a', '160k', '-ar', '48000', '-shortest',
            '-movflags', '+faststart', str(args.output.resolve())]
    try:
        subprocess.run(cmd, check=True)
    except subprocess.CalledProcessError as exc:
        parser.exit(exc.returncode or 1, 'FFmpeg failed; check the error above. The output may be incomplete.\n')
    print(args.output)


if __name__ == '__main__':
    main()
