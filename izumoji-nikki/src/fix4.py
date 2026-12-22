from pathlib import Path
def r(f,L):
    s=Path(f).read_text(encoding='utf-8')
    for a,b in L: assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
    Path(f).write_text(s,encoding='utf-8',newline='\n')
r('t1.txt',[('若いころ都の仮住まいで、朝夕の雑用をしてくれた青年。別れの歌を','都の仮住まいで、朝夕の雑用をしてくれた人。別れの歌を')])
r('t2.txt',[('両段再拝は、二度の拝礼を二回重ねる作法、八つの拍手とあわせて、出雲で今も重んじられる四拍手とは数え方が違う。','両段再拝は、二度の拝礼を二回重ねる作法とされる。八つの拍手は、いまの神社で一般的な二つより、ずっと多い。'),('若い宗喬に背負われた','宗喬に背負われた')])
