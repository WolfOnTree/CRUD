from matplotlib import pyplot as plt
from io import BytesIO

def create_chart(statistics: dict):
    labels = ["Выполнено", "В процессе", "Создано"]
    values = list(statistics.values())

    fig, ax = plt.subplots()
    ax.bar(labels, values)
    ax.set_title("Статистика задач")
    buffer = BytesIO()
    fig.savefig(buffer, format="png", bbox_inches="tight")
    buffer.seek(0)
    plt.close(fig)
    return buffer