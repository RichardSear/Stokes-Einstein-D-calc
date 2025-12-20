
import streamlit as st
from numpy import pi

st.title("Simple Calculator for Stokes-Einstein approx for diffusion constant")
T=298
st.write('assumes temperature = ',T,' K')
kT=1.381e-23*T
formatted_kT = f"{kT:.4e}"   # 4 digits after decimal
st.write(formatted_kT)

st.write('so kT ',kT, ' J')
eta_W=0.89e-3
st.write('viscosity ',round(eta_W*1.0e3,3),' mPa')

R_H_nm = st.number_input(r"enter hydrodynamic radius $R_H$ in nanometres", value=1.0)
R_H=R_H_nm*1.0e-9
#b = st.number_input("Second number", value=0.0)
D_SE=kT/(6.0*pi*eta_W*R_H)
st.write('Stokes-Einstein expression:')
st.write(r'$D_{SE}=kT/(6\pi\eta_WR_H)$')

if st.button("Compute S-E D"):
    st.write("Result:", D_SE,' m^2/s')
    st.write("Result:", round(D_SE*1.0e12,3),' μm^2/s')



