"""Rebuilds the interface's icons from Framework7 Icons (MIT, iOS style).
Usage: python3 icons-ios.py <folder of framework7-icons svg files>"""
import re, sys, pathlib
src = pathlib.Path(sys.argv[1]); out = pathlib.Path(__file__).parent / "assets/icons"
M = dict(l.split() for l in """
archive archivebox
arrow-down arrow_down
arrow-left arrow_left
ban nosign
bell bell
bell-off bell_slash
calendar calendar
camera camera
check checkmark_alt
check-check checkmark_2
chevron-down chevron_down
chevron-left chevron_left
chevron-right chevron_right
chevron-up chevron_up
list-checks list_bullet
circle-alert exclamationmark_circle
circle-check checkmark_circle
circle-x xmark_circle
circle-dashed status
clock clock
contact person_crop_circle
copy doc_on_doc
download arrow_down_to_line
timer timer
ellipsis ellipsis
eraser delete_left
external-link arrow_up_right_square
eye eye
eye-off eye_slash
file-text doc_text
forward arrowshape_turn_up_right
heart heart
image photo
inbox tray
info info_circle
keyboard keyboard
link link
lock lock
lock-open lock_open
log-out square_arrow_right
map-pin location
maximize-2 arrow_up_left_arrow_down_right
message-circle chat_bubble
mic mic
mic-off mic_slash
minimize-2 arrow_down_right_arrow_up_left
minus minus
monitor desktopcomputer
moon moon
music music_note_2
panel-left sidebar_left
paperclip paperclip
pause pause_fill
pencil pencil
phone phone
phone-incoming phone_arrow_down_left
phone-missed phone_down
phone-off phone_down_fill
phone-outgoing phone_arrow_up_right
phone-plus phone_badge_plus
pin pin
pin-off pin_slash
play play_fill
plus plus
qr-code qrcode
refresh-cw arrow_clockwise
rotate-ccw rotate_left
rotate-cw rotate_right
reply arrowshape_turn_up_left
search search
send paperplane_fill
settings gear_alt
shield shield
shield-off shield_slash
smartphone device_phone_portrait
smile smiley
square-pen square_pencil
star star
star-fill star_fill
star-off star_slash
sun sun_max
tag tag
trash-2 trash
user person
user-minus person_badge_minus
user-plus person_badge_plus
users person_2
video videocam
volume-2 speaker_2
volume-x speaker_slash
wifi-off wifi_slash
x xmark
""".strip().splitlines())
HEAD = '<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 56 56" fill="#ffffff">'
def body(name): return re.search(r"<svg[^>]*>(.*)</svg>", (src / f"{name}.svg").read_text(), re.S).group(1).strip()
for ours, theirs in M.items():
    (out / f"{ours}.svg").write_text(f"{HEAD}{body(theirs)}</svg>\n")
# Framework7 has no crossed-out camera: its camera, cut by the set's slash.
slash = 'x1="9" y1="9" x2="47" y2="47" stroke-linecap="round"'
(out / "video-off.svg").write_text(f'{HEAD}<mask id="m"><rect width="56" height="56" fill="#ffffff"/><line {slash} stroke="#000000" stroke-width="10"/></mask><g mask="url(#m)">{body("videocam")}</g><line {slash} stroke="#ffffff" stroke-width="3.6"/></svg>\n')
