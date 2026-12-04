def summarize(image):
    values = [pixel for row in image for pixel in row]
    mean = sum(values) / len(values)
    variance = sum((value - mean) ** 2 for value in values) / len(values)
    bright = sum(1 for value in values if value > 0.75) / len(values)
    return {"mean": mean, "variance": variance, "bright_fraction": bright}
