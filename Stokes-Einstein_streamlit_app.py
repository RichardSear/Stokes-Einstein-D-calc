
import streamlit as st
from numpy import pi

st.title("Simple Calculator for Stokes-Einstein approx for diffusion constant")
T=298
st.write('assumes temperature = 298 K')
kT=1.381e-23*T
formatted_kT = f"{kT:.2e}"   # 3 digits after decimal
st.write('so kT ',formatted_kT, ' J')
eta_W=0.89e-3
formatted_eta_W = f"{1.0e3*eta_W:.2f}"   # 3 digits after decimal
st.write('viscosity of water ',formatted_eta_W,' mPa')

R_H_nm = st.number_input(r"enter hydrodynamic radius $R_H$ in nanometres", value=1.0)
formatted_R_H_nm = f"{R_H_nm:.2f}"   # 2 digits after decimal
R_H=R_H_nm*1.0e-9
#b = st.number_input("Second number", value=0.0)
D_SE=kT/(6.0*pi*eta_W*R_H)
st.write('Stokes-Einstein expression:')
st.write(r'$D_{SE}=kT/(6\pi\eta_WR_H)$')
st.markdown("[Wikipedia page for Stokes-Einstein](https://en.wikipedia.org/wiki/Einstein_relation_(kinetic_theory))")


formatted_D = f"{D_SE:.2e}"
st.write(r"$D_{SE}=$ ", formatted_D,r' m$^2$/s for $R_H=$',formatted_R_H_nm,' nm in WATER')
formatted_D = f"{1.0e12*D_SE:.1f}"   # 3 decimal places
st.write(r"$D_{SE}=$ ", formatted_D,r' μm$^2$/s in WATER')
#
eta_AIR=18.6e-6
# as bonus in air
D_SE_AIR=D_SE*eta_W/eta_AIR
formatted_eta_AIR = f"{1.0e6*eta_AIR:.1f}"   # 3 digits after decimal
st.write('... and as bonus in air (viscosity of air ',formatted_eta_AIR,' μPa)')
formatted_D = f"{D_SE_AIR:.2e}"
st.write(r"$D_{SE}=$ ", formatted_D,r' m$^2$/s for $R_H=$',formatted_R_H_nm,' nm in AIR')
formatted_D = f"{1.0e12*D_SE_AIR:.1f}"   # 3 decimal places
st.write(r"$D_{SE}=$ ", formatted_D,r' μm$^2$/s in AIR ')
#
rho_mass=1.0e3
g=10.0
v_sediment=(2.0/9.0)*rho_mass*g*R_H**2/eta_AIR
formatted_v_sed = f"{v_sediment:.2e}"
st.write('now for sedimentation in AIR')
st.write(r"sedimentation speed= ", formatted_v_sed,r' m/s in AIR ')
st.write(r'assuming compact and mass density of water (1000 kg/m$^2$)')

#
st.write('Richard Sear, Dec 2025')
st.markdown("[Streamlit (Python) code from GitHub](https://github.com/RichardSear/Stokes-Einstein-D-calc)")
