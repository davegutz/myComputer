# Git Installation, Workflows & Tag Reversion

Guide for Git command-line setup, repository maintenance, tagging, and procedures for safely reverting or rolling back to a previous tag or commit.

---

## 1. Installation

### Ubuntu / Debian / Lubuntu
```bash
sudo apt update
sudo apt install -y git
```

### Arch / CachyOS
```bash
sudo pacman -Syu git
```

### Initial Configuration
```bash
git config --global user.name "Dave Gutz"
git config --global user.email "davegutz@gmail.com"
git config --global init.defaultBranch main
```

### Authentication: SSH vs HTTPS

GitHub no longer accepts account passwords for Git operations over HTTPS, returning:
> `remote: Invalid username or token. Password authentication is not supported for Git operations.`

Your machine already has an SSH key (`~/.ssh/id_ed25519`) registered and authenticated with GitHub (`davegutz`).

#### 1. Verify SSH Connection
```bash
ssh -T git@github.com
# Should respond: "Hi davegutz! You've successfully authenticated..."
```

#### 2. Switch a Repository Remote from HTTPS to SSH
If a repo was cloned with HTTPS (`https://github.com/davegutz/<repo>.git`), switch it to SSH:
```bash
git remote set-url origin git@github.com:davegutz/<repo>.git
```

#### 3. (Optional) Globally Route All GitHub Operations via SSH
To automatically route all GitHub HTTPS URLs through SSH for every repository on this machine:
```bash
git config --global url."git@github.com:".insteadOf "https://github.com/"
```

---

## 2. Reverting / Rolling Back to a Previous Tag

When you need to restore your codebase to a previous tagged state (e.g., rolling back from `2xDesignOverfits` to `20261128`), the method depends on whether the newer commits have already been pushed to the remote repository (GitHub).

### Step 0: Pre-Reversion Safety Check

Always preserve your current state before rolling back so no work is permanently lost:

```bash
# 1. Verify working directory is clean
git status

# 2. Tag current state if not already tagged
git tag 2xDesignOverfits

# 3. (Optional) Push the tag to remote for safekeeping
git push origin 2xDesignOverfits

# 4. Compare differences between the target tag and HEAD
git diff 20261128..HEAD --stat
```

---

### Option 1: Forward Revert (Recommended & Safest for Pushed Repos)

**Use when:** Commits have already been pushed to `origin/main`, or you want to keep the full commit history intact without rewriting history.

This replaces the entire working tree and staging area with the files from the target tag and creates a new commit on top of `main`.

```bash
# Ensure you are on main
git checkout main

# Overwrite working directory and staging index to match the target tag exactly
git restore --source=20261128 --staged --worktree :/

# (Alternative legacy syntax: git checkout 20261128 -- .)

# Verify changes to be committed
git status

# Commit the reversion
git commit -m "Revert codebase to tag 20261128"

# Push normally (no force push needed)
git push origin main
```

**Advantages:**
- Never breaks downstream clones or collaborators.
- Clean standard `git push`.
- Fully documented in the Git commit history.

---

### Option 2: Hard Reset (Rewriting History)

**Use when:** You want the Git history to look exactly as if the newer commits never occurred on this branch, discarding newer commits from `main`.

> [!WARNING]
> If commits were already pushed to GitHub, this requires a **force push** which rewrites remote branch history.

```bash
# Ensure you are on main
git checkout main

# Hard reset local main branch back to the tag
git reset --hard 20261128

# If not pushed yet: normal push works
# If already pushed to remote: force push with lease
git push --force-with-lease origin main
```

> [!TIP]
> Always use `--force-with-lease` rather than `--force`. `--force-with-lease` checks that nobody else pushed new commits to the remote branch before overwriting.

---

### Option 3: Detached HEAD / New Branch (Inspect & Test First)

**Use when:** You want to test, compile, or inspect the code at the tag without modifying your current branch.

#### Temporary Inspection:
```bash
# Checkout the tag directly (detached HEAD)
git checkout 20261128

# Compile / test your code...

# Return to your normal branch when done
git checkout main
```

#### Branch Off Tag:
```bash
# Create and switch to a new branch starting from the tag
git checkout -b revert-test-branch 20261128
```

---

## 3. Tag Management Reference

| Task | Command |
|------|---------|
| Create lightweight tag | `git tag <tagname>` |
| Create annotated tag | `git tag -a <tagname> -m "Message"` |
| Push specific tag to remote | `git push origin <tagname>` |
| Push all tags to remote | `git push origin --tags` |
| List all tags | `git tag -l` |
| View tag details | `git show <tagname>` |
| Delete local tag | `git tag -d <tagname>` |
| Delete remote tag | `git push origin --delete <tagname>` |

---

## 4. Repository Maintenance & Optimization

```bash
# Aggressive garbage collection to pack loose objects and optimize index
git gc --aggressive --prune=now

# Run garbage collection on specific repos
git -C ~/Documents/GitHub/myLifeSaver gc
git -C ~/Documents/GitHub/mySolarStateOfCharge gc
git -C ~/Documents/GitHub/myComputer gc
```
