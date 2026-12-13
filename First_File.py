# This is a new file and our first commit


#This is our code

print('I love Git')

#This is a change to our code
print('I love merging and branching')

# git status - where things are in the process, have they been added in the repository? have they been commited?

# git add First_File.py - adds the file to the staging area

# git commit -m "First commit" - commits the file to the repository

# git log - shows the history of commits in the repository


# File status: M means modified, A means added, D means deleted, R means renamed, C means copied, U means updated but unmerged (Untracked)


# Using the Source control UI:
    # Stage changes - is git add
    # Commit changes - is git commit

# git checkout <hash> - allows you to go back to a previous commit, but it will be in a detached HEAD state, meaning you are not on any branch. You can create a new branch from here if you want to make changes.

# git checkout master - allows you to go back to the master branch which is the most recent commit in the repository. You can also use git checkout main if your default branch is named main.
    # git switch <branch_name> - allows you to switch to a different branch in the repository. You can also use git checkout <branch_name> to switch branches. The difference is that git switch is a newer command that is more user-friendly and easier to understand, while git checkout is an older command that has more functionality but can be more confusing to use.

# even this works:
    # git checkout -b new_branch master
# it copies the master branch to a new branch called new_branch and switches to it. You can also use git switch -c new_branch master to do the same thing.


# git merge <branch_name> it merges the branches. But it also automatically merges when you checkout to the other branch once you switch the branch
