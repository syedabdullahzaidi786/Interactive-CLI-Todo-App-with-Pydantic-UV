---

description: "Task list for CLI Todo Application implementation"
---

# Tasks: CLI Todo Application

**Input**: Design documents from `/specs/001-cli-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure per implementation plan in src/
- [x] T002 Initialize Python 3.13 project with UV environment
- [x] T003 [P] Create src directory structure: main.py, cli.py, models.py, storage.py

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

Examples of foundational tasks (adjust based on your project):

- [x] T004 [P] Create Task data model in src/models.py with validation
- [x] T005 [P] Create TaskList storage manager in src/storage.py
- [x] T006 Setup CLI argument parsing with argparse in src/cli.py
- [x] T007 Create error handling infrastructure in src/utils.py
- [x] T008 Configure project dependencies and setup.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add a task (Priority: P1) 🎯 MVP

**Goal**: Enable users to add tasks with a required title and optional description, storing them in memory with auto-incremented IDs

**Independent Test**: Can be fully tested by running the add command with a title and verifying that a task is created with the correct details and an auto-incremented ID.

### Implementation for User Story 1

- [x] T009 [P] [US1] Implement Task creation with validation in src/models.py
- [x] T010 [P] [US1] Implement add_task method in src/storage.py
- [x] T011 [US1] Implement add command handler in src/cli.py
- [x] T012 [US1] Integrate add functionality in src/main.py
- [x] T013 [US1] Add input validation for title length (1-100 chars) and description (0-500 chars)
- [x] T014 [US1] Add error handling for empty titles

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View all tasks (Priority: P2)

**Goal**: Enable users to view all tasks with their ID, title, and status indicator

**Independent Test**: Can be fully tested by adding a few tasks and then running the list command to verify all tasks are displayed correctly with their ID, title, and status.

### Implementation for User Story 2

- [x] T015 [P] [US2] Implement list_tasks method in src/storage.py
- [x] T016 [US2] Implement list command handler in src/cli.py
- [x] T017 [US2] Integrate list functionality in src/main.py
- [x] T018 [US2] Add proper display formatting with status indicators (✔/✖)
- [x] T019 [US2] Handle case when no tasks exist

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Mark task complete or incomplete (Priority: P3)

**Goal**: Enable users to mark tasks as complete or incomplete by ID

**Independent Test**: Can be fully tested by adding a task, running the complete command with its ID, and verifying the status changes from incomplete to complete.

### Implementation for User Story 3

- [x] T020 [P] [US3] Implement mark_complete method in src/storage.py
- [x] T021 [P] [US3] Implement mark_incomplete method in src/storage.py
- [x] T022 [US3] Implement complete command handler in src/cli.py
- [x] T023 [US3] Implement incomplete command handler in src/cli.py
- [x] T024 [US3] Integrate complete/incomplete functionality in src/main.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: User Story 4 - Update a task (Priority: P4)

**Goal**: Enable users to update task titles and/or descriptions by ID

**Independent Test**: Can be fully tested by adding a task, running the update command with its ID and new details, and verifying the task is updated correctly.

### Implementation for User Story 4

- [x] T025 [P] [US4] Implement update_task method in src/storage.py
- [x] T026 [US4] Implement update command handler in src/cli.py
- [x] T027 [US4] Integrate update functionality in src/main.py
- [x] T028 [US4] Add validation for updated title and description lengths
- [x] T029 [US4] Add error handling for invalid task IDs

**Checkpoint**: All user stories should now be independently functional

---

## Phase 7: User Story 5 - Delete a task (Priority: P5)

**Goal**: Enable users to delete tasks by ID

**Independent Test**: Can be fully tested by adding a task, running the delete command with its ID, and verifying the task is removed from the list.

### Implementation for User Story 5

- [x] T030 [P] [US5] Implement delete_task method in src/storage.py
- [x] T031 [US5] Implement delete command handler in src/cli.py
- [x] T032 [US5] Integrate delete functionality in src/main.py
- [x] T033 [US5] Add error handling for invalid task IDs

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T034 [P] Documentation updates in README.md
- [x] T035 Code cleanup and refactoring
- [x] T036 [P] Add type hints to all functions
- [x] T037 [P] Error message formatting consistency ("Error: [specific issue]")
- [x] T038 [P] Case-sensitive command validation
- [x] T039 Run quickstart.md validation

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3 but should be independently testable
- **User Story 5 (P5)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3/US4 but should be independently testable

### Within Each User Story

- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all models for User Story 1 together:
Task: "Implement Task creation with validation in src/models.py"
Task: "Implement add_task method in src/storage.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
   - Developer E: User Story 5
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence