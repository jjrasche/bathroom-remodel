# Three to-scale bathroom layouts. Rows calibrated ~4:1 for a loose-line-height renderer.
W_IN, L_IN = 108, 144            # room: 9' wide (x) x 12' deep (y)
CX, CY = 3.0, 12.0               # inches per char / per row (calibrated)
COLS = int(round(W_IN/CX))       # 36
ROWS = int(round(L_IN/CY))       # 12
def cx(i): return int(round(i/CX))
def cy(i): return int(round(i/CY))

def make(fixtures, door, window, openings=()):
    g = [[' ' for _ in range(COLS+1)] for _ in range(ROWS+1)]
    def hline(y,x0,x1):
        for x in range(x0,x1+1): g[y][x]='-'
    def vline(x,y0,y1):
        for y in range(y0,y1+1): g[y][x]='|'
    def box(x0,y0,x1,y1,label='',vert=False):
        hline(y0,x0,x1); hline(y1,x0,x1); vline(x0,y0,y1); vline(x1,y0,y1)
        for (yy,xx) in [(y0,x0),(y0,x1),(y1,x0),(y1,x1)]: g[yy][xx]='+'
        if label and not vert:
            row=(y0+y1)//2; s=x0+1+((x1-x0-1)-len(label))//2
            for i,c in enumerate(label):
                if x0<s+i<x1: g[row][s+i]=c
        if label and vert:
            col=(x0+x1)//2; s=y0+1+((y1-y0-1)-len(label))//2
            for i,c in enumerate(label):
                if y0<s+i<y1: g[s+i][col]=c
    box(0,0,COLS,ROWS)                                   # room shell
    for f in fixtures:
        box(cx(f[0]),cy(f[1]),cx(f[2]),cy(f[3]),f[4], f[5] if len(f)>5 else False)
    for x in range(cx(window[0]),cx(window[1])+1):        # window over glass wall
        if g[0][x]=='-': g[0][x]='='
    for x in range(cx(door[0]),cx(door[1])+1):            # door gap
        if g[ROWS][x]=='-': g[ROWS][x]=' '
    for (ox,oy) in openings:                              # doorways in inner walls
        g[cy(oy)][cx(ox)]=' '
    return '\n'.join(''.join(r) for r in g)

d1 = [(24,6,84,38,'TUB'),(0,54,22,120,'SINK'),(60,48,108,92,'SHOWER'),(78,108,108,144,'WC')]
d2 = [(4,6,64,38,'TUB'),(66,6,108,30,'SINK'),(66,62,108,108,'SHOWER'),(0,108,30,144,'WC')]
d3 = [(24,6,84,38,'TUB'),(60,44,108,104,'SHOWER'),(0,104,36,144,'WC'),(0,48,22,98,'SINK')]

print("OPTION 1  ---  Centerpiece: tub under window, wet wall on the right")
print(make(d1, door=(40,72), window=(24,84)))
print()
print("OPTION 2  ---  Shared glass: tub + sink both under the window")
print(make(d2, door=(40,72), window=(6,106)))
print()
print("OPTION 3  ---  Private WC: enclosed toilet, oversized shower")
print(make(d3, door=(46,78), window=(24,84), openings=[(36,122)]))
