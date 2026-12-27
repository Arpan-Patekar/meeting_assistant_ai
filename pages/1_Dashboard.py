"""All reviewed meetings in one place. Reads SQLite only, so it uses no API."""
import json
from contextlib import closing

import pandas as pd
import streamlit as st

import database

st.set_page_config(page_title="Dashboard", layout="wide")
import nav
nav.sidebar()
st.title("Dashboard")

with closing(database.connect()) as conn:
    rows = conn.execute("SELECT recording, kind, data FROM items").fetchall()
items = [{"meeting": r, "kind": k, **json.loads(d)} for r, k, d in rows]
items = [i for i in items if not i.get("deleted")]
if not items:
    st.info("No meetings yet. Process one on the main page.")
    st.stop()

tasks = pd.DataFrame([i for i in items if i["kind"] == "action_items"],
                     columns=["meeting", "task", "owner", "deadline", "status", "approved"])
active = tasks[tasks.status == "active"]

a, b, c, d = st.columns(4)
a.metric("Meetings", len({i["meeting"] for i in items}))
b.metric("Active tasks", len(active))
c.metric("Awaiting approval", int((~active.approved.astype(bool)).sum()))
d.metric("Missing owner", int((active.owner == "unknown").sum()))

if not active.empty:
    st.subheader("Active tasks by owner")
    st.bar_chart(active.owner.value_counts())

st.subheader("All tasks")
left, right = st.columns(2)
owners = left.multiselect("Owner", sorted(tasks.owner.unique()))
search = right.text_input("Search tasks")
view = tasks
if owners:
    view = view[view.owner.isin(owners)]
if search:
    view = view[view.task.str.contains(search, case=False, regex=False)]
st.dataframe(view, hide_index=True, width="stretch")
