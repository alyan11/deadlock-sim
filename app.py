import streamlit as st
import simpy
from simulation import Process, detect_deadlock

st.set_page_config(page_title="Deadlock Simulation")

st.title("Distributed Deadlock Detection (WFG)")

n = st.slider("Number of Processes", 2, 10, 4)

if st.button("Run Simulation"):
    env = simpy.Environment()
    logs = []
    processes = []

    for i in range(n):
        p = Process(env, i, processes, logs)
        processes.append(p)

    for p in processes:
        env.process(p.run())

    for _ in range(15):
        env.step()
        detect_deadlock(processes, logs)

    st.success("Simulation Completed")

    st.subheader("Logs")
    for log in logs:
        st.write(log)