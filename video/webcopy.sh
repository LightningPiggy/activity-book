#!/bin/sh
# The website's copy of the intro video (lightningpiggy.com/community/educators/): 1920 x 1080, H.264 by x264
# (quality 25, the slow preset with hex motion search, peaks held to 4.4 Mbit/s, BT.709 colour), which keeps text and
# pictures sharper than macOS's own encoder at this size. The film's own sound (work/sound.m4a, not compressed again),
# its cover picture (work/thumbnail.jpg) and its index in front, so it starts playing at once. Made from the frames
# (work/frames/), not from the finished film, so the picture is compressed only once. Needs ffmpeg (Homebrew's, with
# x264).
#
#     sh video/webcopy.sh      # -> video/work/lightning-piggy-activity-book.mp4
set -e
cd "$(dirname "$0")"
out=work/lightning-piggy-activity-book.mp4
ffmpeg -hide_banner -loglevel error -y \
  -framerate 30 -i work/frames/%05d.jpg -i work/sound.m4a -i work/thumbnail.jpg \
  -t 105.5 -map 0:v -map 1:a -map 2:v \
  -filter:v:0 "scale=1920:1080:flags=lanczos:out_color_matrix=bt709:out_range=tv,format=yuv420p,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv" \
  -c:v:0 libx264 -preset slow -crf 25 -profile:v:0 high \
  -x264-params "me=hex:b-adapt=1:vbv-maxrate=4400:vbv-bufsize=8800" \
  -colorspace:v:0 bt709 -color_primaries:v:0 bt709 -color_trc:v:0 bt709 -color_range:v:0 tv \
  -c:v:1 copy -disposition:v:1 attached_pic -c:a copy \
  -map_metadata -1 -movflags +faststart "$out"
ls -l "$out" | awk '{printf "%s: %.1f MB\n", $9, $5 / 1e6}'
