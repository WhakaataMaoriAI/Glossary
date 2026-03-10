import re

with open('/Users/martin/Desktop/hangarau/waharoa-design-system.html', 'r') as f:
    ds = f.read()

match = re.search(r'--asset-koru-white:\s*url\(.(data:image/png;base64,[^.]+).\)', ds)
koru_src = match.group(1)

with open('/Users/martin/Desktop/hangarau/waharoa-portal.html', 'r') as f:
    portal = f.read()

# Replace contents inside .logo-icon div (the SVG) with the real koru img
old = re.search(r'(<div class="logo-icon">)(.*?)(</div>)', portal, re.DOTALL)
if old:
    new_inner = f'<img src="{koru_src}" style="width:22px;height:22px;">'
    portal = portal[:old.start()] + old.group(1) + new_inner + old.group(3) + portal[old.end():]
    with open('/Users/martin/Desktop/hangarau/waharoa-portal.html', 'w') as f:
        f.write(portal)
    print("Done - koru embedded successfully")
else:
    print("ERROR: logo-icon div not found")
