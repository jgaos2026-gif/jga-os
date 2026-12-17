# SB712 All-In-One Integrity Core

## Overview

SB712 here is a copy of the SB712 integrity core (file verification nodes, quarantine, ghost snapshots, a hash-chained ledger). The canonical SB712 code lives in the `sb-712` repository; this folder is a snapshot of it. Only what the tests listed under "What is tested" below exercise is claimed.

## Architecture

### Core Components

1. **TruthNode** - Verifies file existence and non-empty state
2. **VerificationCheckpoint** (3x) - Triple SHA256 verification chain
3. **SilenceMeshNode** - Blocks risky file extensions
4. **SolidBlockNode** - Detects path traversal and naming exploits
5. **GasNode** - Entropy analysis and anomaly detection
6. **HunterNode** - Hostile string pattern matching
7. **CleanerNode** - Filename sanitization verification
8. **AnchorNode** - Hash-based file identity verification
9. **HealthNode** - System resource monitoring
10. **CoolingNode** - Runtime stability tracking
11. **PhoenixNode** - Ghost-based file resurrection
12. **MorphousHealingLoop** - Autonomous corruption detection and repair

### Key Law

```
NO ACTIVE STATE BECOMES TRUSTED STATE WITHOUT VERIFICATION
```

Every file must pass all verification nodes before promotion to TRUSTED state.

## Operational States

- **INTAKE** - New files awaiting verification
- **TRUSTED** - Verified and safe files with ghost snapshots
- **QUARANTINE** - Suspicious or failed verification files
- **GHOST** - Snapshot backups for resurrection

## Usage

### Initialize System

```bash
python core.py --init
```

### Watch Mode (Continuous Operation)

```bash
python core.py --watch
```

### Scan Intake Directory

```bash
python core.py --scan
```

### Self-Healing

```bash
python core.py --heal
```

### Verify Ledger Chain

```bash
python core.py --ledger
```

### System Status

```bash
python core.py --status
```

### Self-Test

```bash
python core.py --selftest
```

## Software fault-injection simulation (`radiation_simulation.py`)

Despite the file name, this is a **software-only** simulation: it flips
bits, deletes files and edits ledger lines on disk, then re-hashes the
files against `data/manifest.json`. It is not radiation testing and not
physical qualification of any kind. It does **not** heal anything.

```bash
SB712_ROOT=/path/to/root python radiation_simulation.py   # exit 2 if any assessment could not be made
```

### Simulation Intensities

- **LOW** - 1 byte flip
- **MEDIUM** - 2 byte flips, 1 ledger corruption
- **HIGH** - 3 byte flips, 2 ledger corruptions, 1 file deletion
- **CRITICAL** - 5 byte flips, 3 ledger corruptions, 2 file deletions

## Data Flow

```
INTAKE → NODE_PIPELINE → OMEGA_DECISION
                              ↓
                    ┌─────────┼─────────┐
                    ↓         ↓         ↓
                TRUSTED   REVIEW   QUARANTINE
                    ↓
            GHOST_SNAPSHOT
                    ↓
              MANIFEST_UPDATE
                    ↓
              LEDGER_ENTRY
```

## Healing Mechanism

`core.py --heal` describes a ghost-snapshot restore path. It is **not
covered by any test in this repository** (see "Not yet proven").

## Ledger Chain

Immutable transaction log with cryptographic chaining:

```json
{
  "seq": 1,
  "timestamp": "2026-06-14T12:00:00.000Z",
  "event_type": "PROMOTED_TRUSTED",
  "payload": { ... },
  "prev_hash": "GENESIS",
  "hash": "abc123..."
}
```

## What is tested (2026-12-17)

`python3 -m unittest discover -s tests -v` (tests/test_sb712_radiation_simulation.py, 8 tests, all pass on Linux / Python 3.12):

- A single bit flip at any tested position, a random byte change, a truncation and an empty (partial) write are each counted as **corrupted** by `assess_integrity` (SHA-256 against the manifest), never as intact.
- A deleted file is counted as **missing**.
- An unreadable manifest is reported as an error with 0 files intact.
- `radiation_simulation.py` exits 2 when an assessment could not be made (it exited 0 before), and no longer prints healing steps it never performed.

## Not yet proven

Healing/resurrection, ledger immutability under attack, atomic writes,
the entropy and hostile-pattern nodes, watch mode, and the Windows
default root (`C:\JGA\JGA_ENTERPRISE_OS`) have no tests here.

## Reports

All operations generate JSON reports in `/reports`:

- `sb712_all_in_one_selftest_report.json`
- `radiation_simulation_report.json`

## System Constitution

The SB712 system operates under these principles:

1. **Verification First** - No exceptions to verification pipeline
2. **Immutability** - Ledger chain is append-only
3. **Healing** - Intended recovery from snapshots (untested here)
4. **Transparency** - All operations logged and reportable
5. **Isolation** - Quarantine protects other systems

---

*SB712 All-In-One Integrity Core v1.0*
