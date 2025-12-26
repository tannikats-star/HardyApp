import streamlit as st
import matplotlib.pyplot as plt

st.title("Калькулятор Харди–Вайнберга с дрейфом и визуализацией")

# Ввод данных
f_aa_input = st.number_input("Частота рецессивных гомозигот (aa)", min_value=0.0, max_value=1.0, value=0.08, step=0.01)
genotype = st.selectbox("Гибнет генотип", ["AA","Aa","aa"])
percent = st.slider("Процент гибели", min_value=0, max_value=100, value=30)

# Расчеты
q = round(f_aa_input**0.5,4)
p = round(1 - q,4)
f_AA = round(p**2,4)
f_Aa = round(2*p*q,4)
f_aa = round(f_aa_input,4)

pop_before = {"AA": f_AA, "Aa": f_Aa, "aa": f_aa}

d = percent/100
pop_after = pop_before.copy()
pop_after[genotype] = round(pop_before[genotype]*(1-d),4)
total_after = round(sum(pop_after.values()),4)

f_AA_after = round(pop_after["AA"]/total_after,4)
f_Aa_after = round(pop_after["Aa"]/total_after,4)
f_aa_after = round(pop_after["aa"]/total_after,4)
p_after = round(f_AA_after + 0.5*f_Aa_after,4)
q_after = round(f_aa_after + 0.5*f_Aa_after,4)

# Вывод текста
st.subheader("Исходная популяция")
st.write(f"Частоты генотипов: AA={pop_before['AA']}, Aa={pop_before['Aa']}, aa={pop_before['aa']}")
st.write(f"Частоты аллелей: p={p}, q={q}")

st.subheader("После гибели")
st.write(f"Доля выживших: {total_after}")
st.write(f"Частоты генотипов: AA={f_AA_after}, Aa={f_Aa_after}, aa={f_aa_after}")
st.write(f"Частоты аллелей: p={p_after}, q={q_after}")

# Визуализация
def plot_population(pop, title):
    fig, ax = plt.subplots(figsize=(6,2))
    labels = list(pop.keys())
    sizes = [pop[l] for l in labels]
    colors = ['royalblue', 'purple', 'red']
    left = 0
    for i, size in enumerate(sizes):
        ax.barh([0], size, left=left, color=colors[i], edgecolor='black', height=0.3)
        left += size
    ax.set_xlim(0,1)
    ax.set_yticks([])
    ax.set_title(title)
    ax.legend(labels, bbox_to_anchor=(1.05, 1), loc='upper left')
    st.pyplot(fig)

plot_population(pop_before, "До гибели")
plot_population({"AA": f_AA_after, "Aa": f_Aa_after, "aa": f_aa_after}, "После гибели")