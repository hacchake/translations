# 使い方: img.py 面 名 … → images/reigenki-名.jpg（片側の丁）
import sys
from PIL import Image
S=sys.argv[1]
for a,n in zip(sys.argv[2::2],sys.argv[3::2]):
    im=Image.open(f'{S}/n51/f/f{a[:-1]}.jpg');w,h=im.size
    x=im.crop((int((.508 if a[-1]=='R' else .115)*w),int(.06*h),int((.91 if a[-1]=='R' else .515)*w),int(.945*h)));x.thumbnail((1200,1500));x.save(f'images/reigenki-{n}.jpg',quality=88);print(n,x.size)
