def rounded_rect(canvas, x1, y1, x2, y2, radius, color):

    points = [x1 + radius,y1,
              x2 - radius, y1,
              x2, y1,
              x2, y1 + radius,
              x2, y2 - radius,
              x2, y2,
              x2 - radius, y2,
              x1 + radius, y2,
              x1, y2,
              x1, y2 - radius,
              x1, y1 + radius,
              x1, y1]
    canvas.create_polygon(points, smooth=True, fill=color, outline="")
