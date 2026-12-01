# STEP ONE : CLONE (every member does it once)
in the Terminal : 
git clone https://github.com/USERNAME/numerical-stroop-task.git
cd numerical-stroop-task

# DAILY WORKFLOW
git pull                      # 1. always first: get the others' changes
# 2. edit files, run the experiment
git status                    # 3. see what changed
git add experiment.py         #    add specific files (avoid adding stray files)
git commit -m "Message to summarizes the changes you made"
git push                      # 4. send your commit to GitHub

If git push is rejected, someone pushed before you. Run git pull, then git push again.

# SPLIT THE WORK BY FILE
to be discussed together on wednesday
