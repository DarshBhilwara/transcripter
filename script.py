import os
import subprocess
import re


def download_subs(url):
    print("[+] Downloading subtitles using yt-dlp...")
    for i in range(5):
        try:
            subprocess.run([
                "yt-dlp",
                "--cookies", "cookies.txt",
                "--write-subs",
                "--write-auto-subs",
                "--sub-lang", "en",
                "--sub-format", "vtt",
                "--skip-download",
                "--output", "subtitle.%(ext)s",
                url
            ], check=True)
            break
        except subprocess.CalledProcessError:
            print("[!] Retry due to error...")


def find_vtt_file():
    for file in os.listdir():
        if file.endswith(".vtt") and file.startswith("subtitle"):
            return file
    return None


def clean_vtt(file_path):
    print("[+] Cleaning transcript...")
    with open(file_path, "r", encoding="utf-8") as f:
        lines = f.readlines()
    cleaned_lines = []
    seen = set()
    for line in lines:
        line = line.strip()
        # skip timestamps and metadata
        if "-->" in line or line.startswith("WEBVTT") or not line:
            continue
        # remove HTML tags
        line = re.sub(r"<.*?>", "", line)
        # remove duplicates
        if line not in seen:
            seen.add(line)
            cleaned_lines.append(line)
            cleaned_lines.append('\n')
    return " ".join(cleaned_lines)


def save_output(text):
    with open("transcript.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print("[+] Saved as transcript.txt")


url = input("Enter URL: ").strip()
download_subs(url)
vtt_file = find_vtt_file()
if not vtt_file:
    print("[-] No subtitle file found.")
    exit()
text = clean_vtt(vtt_file)
save_output(text)
os.remove(vtt_file)
print("[+] Done!")
