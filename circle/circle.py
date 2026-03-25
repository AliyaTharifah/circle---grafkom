import matplotlib.pyplot as plt

def midpoint_circle(xc, yc, r):
    x = 0
    y = r
    p = 1 - r

    points = []

    while x <= y:
        points.extend([
            (xc + x, yc + y),
            (xc - x, yc + y),
            (xc + x, yc - y),
            (xc - x, yc - y),
            (xc + y, yc + x),
            (xc - y, yc + x),
            (xc + y, yc - x),
            (xc - y, yc - x)
        ])

        x += 1

        if p < 0:
            p = p + 2*x + 1
        else:
            y -= 1
            p = p + 2*x + 1 - 2*y

    return points

xc = int(input("Masukkan koordinat pusat x: "))
yc = int(input("Masukkan koordinat pusat y: "))
r = int(input("Masukkan radius: "))

circle_points = midpoint_circle(xc, yc, r)

x_vals = [p[0] for p in circle_points]
y_vals = [p[1] for p in circle_points]

plt.scatter(x_vals, y_vals)
plt.gca().set_aspect('equal', adjustable='box')
plt.title("Midpoint Circle")
plt.grid()
plt.show()