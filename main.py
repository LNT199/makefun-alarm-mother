"""Print the alarm clock's excuse and save it to /output/entry.txt when possible."""

entry = "Daniel, four rings you ignored, so I let you sleep — and told your mother you miss her cooking. She starts tomorrow at six."
print(entry)

try:
    with open("/output/entry.txt", "w", encoding="utf-8") as output:
        output.write(entry)
except OSError:
    pass
