@echo off
SET TARGET=trendingtravel

REM
jq -s "." %TARGET%\*.json > %TARGET%_all.json

REM 
jq -r ^
".[] |
 .node |
 [
   .shortcode,
   \"https://www.instagram.com/p/\" + .shortcode + \"/\",
   .edge_media_preview_like.count,
   .edge_media_to_comment.count,
   (.video_view_count // \"\"),
   (.edge_media_to_caption.edges[0].node.text // \"\"),
   .taken_at_timestamp
 ] | @csv" %TARGET%_all.json > %TARGET%_posts.csv

echo.
echo ✅ CSV created: %TARGET%_posts.csv
pause
