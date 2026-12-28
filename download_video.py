#!/usr/bin/env python3
"""
Video Downloader for Linux
Downloads videos (Vimeo, YouTube, etc.) using yt-dlp and ffmpeg.

Usage:
    python3 download_video.py <URL> [URL2 ...]
    python3 download_video.py urls.txt
    python3 download_video.py -o /path/to/target/folder urls.txt

Example:
    python3 download_video.py "https://vimeo.com/1247854664/bce305e34c?fl=pl&fe=ti"
"""

import os
import re
import sys
import shutil
import argparse
import subprocess
from pathlib import Path

VIMEO_UNLISTED_RE = re.compile(
    r"^https?://(?:www\.)?vimeo\.com/(?:videos?/)?(\d+)/([\da-fA-F]{10})(?:[/?#].*)?$"
)


def normalize_vimeo_url(url, use_cookies=False):
    """Convert unlisted vimeo.com/<id>/<hash> URLs to player.vimeo.com when unauthenticated.

    Recent yt-dlp versions route vimeo.com/<id>/<hash> URLs through Vimeo's 'web' API client,
    which requires login cookies, whereas Vimeo's player URL works directly with the hash.
    """
    if use_cookies:
        return url
    match = VIMEO_UNLISTED_RE.match(url)
    if match:
        video_id, unlisted_hash = match.groups()
        return f"https://player.vimeo.com/video/{video_id}?h={unlisted_hash}"
    return url

def check_dependencies():
    """Verify that yt-dlp and ffmpeg are installed."""
    missing = []
    if not shutil.which("yt-dlp"):
        missing.append("yt-dlp")
    if not shutil.which("ffmpeg"):
        missing.append("ffmpeg")

    if missing:
        print(f"[Error] Required tools missing: {', '.join(missing)}")
        print("Install them on Ubuntu / Lubuntu with:")
        print(f"  sudo apt install -y {' '.join(missing)}")
        sys.exit(1)

def collect_urls(inputs):
    """Parse inputs (URLs or text files containing URLs) or prompt user."""
    urls = []
    for item in inputs:
        item_path = Path(item)
        if item_path.is_file():
            # Read URLs from a text file (one per line)
            with open(item_path, "r", encoding="utf-8") as f:
                for line in f:
                    cleaned = line.strip()
                    if cleaned and not cleaned.startswith("#"):
                        urls.append(cleaned)
        elif item.startswith("http://") or item.startswith("https://"):
            urls.append(item)

    if not urls:
        print("Video Downloader")
        print("Usage: python3 download_video.py [-o <output_dir>] <URL1 | urls.txt>\n")
        user_input = input("Enter video URL: ").strip()
        if user_input:
            urls.append(user_input)

    return urls

def download_video(url, output_dir, cookies_from_browser=None, cookies=None):
    """Download a video using yt-dlp with best quality merged into MP4."""
    output_template = str(output_dir / "%(title)s.%(ext)s")
    use_cookies = bool(cookies_from_browser or cookies)
    fetch_url = normalize_vimeo_url(url, use_cookies=use_cookies)

    cmd = [
        "yt-dlp",
        "--format", "bv*+ba/b",
        "--merge-output-format", "mp4",
        "--output", output_template,
        "--no-mtime",
        "--console-title",
    ]
    if cookies_from_browser:
        cmd.extend(["--cookies-from-browser", cookies_from_browser])
    if cookies:
        cmd.extend(["--cookies", str(Path(cookies).expanduser().resolve())])
    cmd.append(fetch_url)

    print(f"\n=======================================================")
    print(f" Fetching: {url}")
    if fetch_url != url:
        print(f" Player:   {fetch_url}")
    print(f" Target:   {output_dir}")
    print(f"=======================================================\n")

    result = subprocess.run(cmd)
    return result.returncode == 0

def parse_args():
    parser = argparse.ArgumentParser(
        description="Video Downloader for Linux using yt-dlp and ffmpeg",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""Examples:
  python3 download_video.py "https://vimeo.com/12345678"
  python3 download_video.py videos.txt
  python3 download_video.py -o /media/daveg/Lib/Videos/Yoga/CoastToCoast2021 videos.txt
  python3 download_video.py --cookies-from-browser chrome videos.txt
"""
    )
    parser.add_argument("inputs", nargs="*", help="Video URLs or text file(s) containing URLs")
    parser.add_argument("-o", "--output-dir", "-d", "--dir", default=None,
                        help="Target directory to save downloaded videos (defaults to current directory, or ~/Music if run from home)")
    parser.add_argument("--cookies-from-browser", default=None,
                        help="Browser to read cookies from (e.g., chrome, firefox) for login-required videos")
    parser.add_argument("--cookies", default=None,
                        help="Path to a Netscape-format cookies.txt file for login-required videos")
    return parser.parse_args()

def main():
    check_dependencies()
    args = parse_args()

    # Determine output directory
    if args.output_dir:
        target_dir = Path(args.output_dir).expanduser().resolve()
    else:
        cwd = Path.cwd().resolve()
        if cwd == Path.home().resolve():
            target_dir = Path.home() / "Music"
        else:
            target_dir = cwd

    target_dir.mkdir(parents=True, exist_ok=True)

    urls = collect_urls(args.inputs)
    if not urls:
        print("[!] No URLs provided. Exiting.")
        sys.exit(0)

    print(f"Found {len(urls)} video(s) to download into: {target_dir}")

    successful = 0
    failed = []

    for idx, url in enumerate(urls, 1):
        print(f"\n[{idx}/{len(urls)}] Processing: {url}")
        if download_video(
            url,
            target_dir,
            cookies_from_browser=args.cookies_from_browser,
            cookies=args.cookies,
        ):
            successful += 1
        else:
            failed.append(url)

    print("\n-------------------------------------------------------")
    print(f"Downloads Complete: {successful}/{len(urls)} successful")
    if failed:
        print(f"Failed ({len(failed)}):")
        for f in failed:
            print(f"  • {f}")
        if not (args.cookies_from_browser or args.cookies) and any("vimeo.com" in f for f in failed):
            print("\nTip: For login-restricted Vimeo videos, try --cookies-from-browser chrome (or --cookies cookies.txt).")
    print(f"Files saved in: {target_dir}")
    print("-------------------------------------------------------")

if __name__ == "__main__":
    main()
