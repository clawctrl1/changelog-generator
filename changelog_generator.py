#!/usr/bin/env python3
"""
Changelog Generator - Generate a structured CHANGELOG.md from git history
"""

import subprocess
import os
import sys

# Add git to PATH
git_path = r"C:\Program Files\Git\bin"
if git_path not in os.environ.get('PATH', ''):
    os.environ['PATH'] = git_path + os.pathsep + os.environ.get('PATH', '')
import re
from datetime import datetime
from pathlib import Path


def get_git_log():
    """Get git commit history since last tag"""
    try:
        # Get last tag
        result = subprocess.run(
            ['git', 'describe', '--tags', '--abbrev=0'],
            capture_output=True, text=True, encoding='utf-8', errors='ignore'
        )
        last_tag = result.stdout.strip() if result.returncode == 0 and result.stdout else None
        
        # Get commits since last tag
        if last_tag:
            cmd = ['git', 'log', f'{last_tag}..HEAD', '--pretty=format:%s|||%b|||%an']
        else:
            cmd = ['git', 'log', '--pretty=format:%s|||%b|||%an', '-n', '100']
        
        result = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='ignore')
        commits = result.stdout.strip().split('\n') if result.stdout and result.stdout.strip() else []
        return commits, last_tag
    except Exception as e:
        print(f"Error: {e}")
        return [], None


def categorize_commit(message):
    """Categorize commit based on conventional commit format"""
    message = message.lower().strip()
    
    patterns = {
        'Fixed': [r'^fix:', r'^bug:', r'^hotfix:', r'fixes\s+#\d+'],
        'Added': [r'^feat:', r'^feat\([^)]+\):', r'^add:', r'^new:'],
        'Changed': [r'^chore:', r'^refactor:', r'^update:', r'^change:'],
        'Removed': [r'^remove:', r'^delete:', r'^drop:', r'^deprecate:']
    }
    
    for category, pattern_list in patterns.items():
        for pattern in pattern_list:
            if re.search(pattern, message):
                return category
    
    return 'Changed'  # Default category


def parse_commits(commits):
    """Parse commits into categorized sections"""
    categories = {
        'Added': [],
        'Fixed': [],
        'Changed': [],
        'Removed': []
    }
    
    for commit in commits:
        if not commit.strip():
            continue
        
        parts = commit.split('|||')
        message = parts[0].strip()
        
        if message:
            category = categorize_commit(message)
            categories[category].append(message)
    
    return categories


def generate_changelog(categories, last_tag=None):
    """Generate CHANGELOG.md content"""
    now = datetime.now().strftime('%Y-%m-%d')
    
    changelog = f"""# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

"""
    
    version = last_tag.lstrip('v') if last_tag else 'Unreleased'
    changelog += f"## [{version}] - {now}\n\n"
    
    for category in ['Added', 'Fixed', 'Changed', 'Removed']:
        if categories[category]:
            changelog += f"### {category}\n"
            for item in categories[category]:
                changelog += f"- {item}\n"
            changelog += "\n"
    
    return changelog


def main():
    """Main function"""
    print("Generating changelog...")
    
    commits, last_tag = get_git_log()
    
    if not commits:
        print("No commits found")
        return
    
    categories = parse_commits(commits)
    changelog = generate_changelog(categories, last_tag)
    
    # Write to file
    output_file = Path('CHANGELOG.md')
    output_file.write_text(changelog, encoding='utf-8')
    
    print(f"CHANGELOG.md generated successfully!")
    print(f"Found {sum(len(v) for v in categories.values())} commits")
    print(f"   - Added: {len(categories['Added'])}")
    print(f"   - Fixed: {len(categories['Fixed'])}")
    print(f"   - Changed: {len(categories['Changed'])}")
    print(f"   - Removed: {len(categories['Removed'])}")
    print(f"\nOutput: {output_file.absolute()}")


if __name__ == '__main__':
    main()
