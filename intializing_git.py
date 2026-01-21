import os
import subprocess
value=int(input(''' 
1.create venv
2.intialize git repo
3.commit changes to git repo'''))

def commit(msg):
    subprocess.run("git add .",shell=True)
    subprocess.run(f'git commit -m "{msg}"',shell=True)
    subprocess.run("git push")

def intializing():
    with open(".gitignore",'w') as file:
        file.write(".venv/\n")
    repo_link=input("give the repo link here")

    subprocess.run("git init",shell=True)
    subprocess.run("git add .",shell=True)
    subprocess.run('git commit -m "first commit"',shell=True)
    subprocess.run("git branch -M main",shell=True)
    subprocess.run(f'git remote add origin {repo_link}',shell=True)
    subprocess.run("git push -u origin main",shell=True)


if value==1:
    subprocess.run("python -m venv .venv")
    subprocess.run(".venv\Scripts\Activate.ps1")
elif value==2:
    intializing()
elif value==3:
    msg=input("enter the commit msg")
    commit(msg)
    

