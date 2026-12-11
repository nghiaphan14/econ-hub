@echo off
rem Tai data tu dong + build dashboard. Data VN va su kien do agent (AGENT_WEEKLY.md) cap nhat.
cd /d %~dp0
python fetch.py >> logs\run.log 2>&1
python build.py >> logs\run.log 2>&1
