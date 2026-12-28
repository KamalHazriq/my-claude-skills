# Join the pieces with the sound (picture is not encoded again) and make the other sizes.
#   bash kit/export.sh pieces   draft.mp4        720p draft + a phone copy under 30 MB
#   bash kit/export.sh pieces4k final-4K.mp4     4K final + a 1080p copy for Instagram
set -e; D=$1; O=$2; NN=$(cat nn.txt); n=$(ls $D/*.ok | wc -l); need=$(( (NN+239)/240 )); [ "$n" = "$need" ] || { echo "only $n of $need pieces"; exit 1; }
C="-colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv"
for i in $(seq -f %05g 0 $((need-1))); do echo "file '$D/$i.mp4'"; done > list.txt
ffmpeg -nostdin -v error -y -f concat -safe 0 -i list.txt -i a.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -movflags +faststart "$O"
if [ "$D" = pieces4k ]; then ffmpeg -nostdin -v error -y -i "$O" -vf "scale=1080:1920:flags=lanczos,format=yuv420p" -c:v h264_nvenc -preset p7 -tune hq -rc vbr -cq 21 -b:v 0 -maxrate 20M -bufsize 40M -profile:v high -bf 3 -spatial-aq 1 -temporal-aq 1 -c:a copy $C -movflags +faststart "${O%.mp4}-1080p.mp4"
else # HEVC in two passes: stays much sharper than H.264 at the same small size
  R=$(( 29*8192*30/NN - 72 )); [ $R -gt 2500 ] && R=2500; F="hqdn3d=3:2:4:4,scale=540:960:flags=lanczos,format=yuv420p"; X="aq-mode=3:log-level=error:stats=p.log"
  ffmpeg -nostdin -v error -y -i "$O" -vf "$F" -c:v libx265 -preset slow -b:v ${R}k -x265-params "pass=1:slow-firstpass=0:$X" -an -f null -
  ffmpeg -nostdin -v error -y -i "$O" -vf "$F" -c:v libx265 -preset slow -b:v ${R}k -x265-params "pass=2:$X" -tag:v hvc1 -c:a aac -b:a 72k $C -movflags +faststart "${O%.mp4}-phone.mp4"; fi
ls -l "${O%.mp4}"*; ffprobe -v error -select_streams v:0 -show_entries stream=width,height,nb_frames -of csv=p=0 "$O"
