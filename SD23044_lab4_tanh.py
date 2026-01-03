import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

# App title
st.title("Tanh Activation Function")

# Define tanh function
def tanh(x):
    return np.tanh(x)

# Generate input values
x = np.linspace(-10, 10, 100)
y = tanh(x)

# Plot the tanh function
fig, ax = plt.subplots()
ax.plot(x, y)
ax.set_xlabel("Input")
ax.set_ylabel("Output")
ax.set_title("Tanh Function")

# Display plot in Streamlit
st.pyplot(fig)
