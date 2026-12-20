import io, sys

p = sys.argv[1]
s = io.open(p, encoding="utf-8", newline="").read()
BS = chr(92)

n1 = s.count("\r" + "ho")
s = s.replace("\r" + "ho", BS + "rho")
n2 = s.count("\t" + "heta")
s = s.replace("\t" + "heta", BS + "theta")
n3 = s.count("\r" + "ight")
s = s.replace("\r" + "ight", BS + "right")

io.open(p, "w", encoding="utf-8", newline="").write(s)
print("rho:%d theta:%d right:%d" % (n1, n2, n3))
