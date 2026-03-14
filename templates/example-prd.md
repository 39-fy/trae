# Example PRD: Quick Note

## Target Users
Students and knowledge workers who need to quickly capture and organize thoughts during meetings, lectures, or while working.

## Problem Statement
Taking notes across different apps (Google Docs, Notion, paper) makes it hard to find and review information later. Users waste 1-2 hours per week searching for notes they know they wrote.

## Core Features (MVP)
1. **Quick Capture** - Open app and start typing immediately (no clicks required)
2. **Auto-Organize** - Notes are automatically tagged based on content (AI-powered)
3. **Fast Search** - Find any note by content or tag within 1 second

## What We're NOT Doing (v1)
- User accounts - Local storage only, single device
- Collaboration - No sharing or editing by others
- Mobile app - Desktop/web only initially
- Rich formatting - Plain text with markdown support
- File attachments - Text-only notes

## Tech Stack
- Frontend: Next.js + shadcn/ui
- Backend: Next.js API Routes
- Database: Local Storage (indexedDB) for offline capability
- AI: Anthropic API for auto-tagging
- Styling: Tailwind CSS

## Success Criteria
- Users can start typing in a new note within 2 seconds of opening the app
- Notes are automatically tagged with 80%+ accuracy
- Search returns relevant results in under 1 second
- Works offline (notes sync when connection returns)
