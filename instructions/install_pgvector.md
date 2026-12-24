# Install pgvector on Windows

These instructions install pgvector for a PostgreSQL installation using Visual Studio 2026 Build Tools. Replace `<postgresql-root>` with the full path to your PostgreSQL installation directory.

## Prerequisites

- PostgreSQL is installed in a local directory.
- Visual Studio Community 2026 is installed with the **Desktop development with C++** workload.
- Git is installed and available from the command line.
- You have Administrator access.

## 1. Open an Administrator command prompt

1. Open **Visual Studio Installer**.
2. Confirm that **Desktop development with C++** is installed for Visual Studio Community 2026. If it is missing, select **Modify** and install the workload.
3. Open the Start menu.
4. Find **x64 Native Tools Command Prompt for VS 2026**.
5. Right-click it and select **Run as administrator**.

Verify that the Microsoft Program Maintenance Utility is available:

```cmd
nmake /?
```

The command should display `nmake` syntax information. If it is not recognized, reopen the Native Tools Command Prompt or repair the Visual Studio C++ workload.

## 2. Build and install pgvector

In the Administrator command prompt, set `PGROOT` to your PostgreSQL installation directory, then clone the pgvector source:

```cmd
set "PGROOT=<postgresql-root>"
cd %TEMP%
git clone https://github.com/pgvector/pgvector.git
cd pgvector
```

Build pgvector with the Windows makefile:

```cmd
nmake /F Makefile.win
```

Install the compiled extension into PostgreSQL:

```cmd
nmake /F Makefile.win install
```

The install command copies pgvector's extension files into the PostgreSQL installation directory.

## 3. Verify the installation files

Confirm that the following files exist:

```text
<postgresql-root>\lib\vector.dll
<postgresql-root>\share\extension\vector.control
```

You can check them from the command prompt:

```cmd
if exist "%PGROOT%\lib\vector.dll" (echo vector.dll found) else (echo vector.dll missing)
if exist "%PGROOT%\share\extension\vector.control" (echo vector.control found) else (echo vector.control missing)
```

Both checks should print `found`.

## 4. Restart PostgreSQL

Restart the PostgreSQL service so it reloads the newly installed extension files.

From an Administrator PowerShell prompt:

```powershell
Restart-Service postgresql*
```

Alternatively, open **services.msc**, locate the PostgreSQL service, and restart it.

## 5. Enable pgvector in a database

Connect to the target database with `psql`, then run:

```sql
CREATE EXTENSION vector;
```

Verify that the extension is installed:

```sql
SELECT * FROM pg_extension WHERE extname = 'vector';
```

The query should return a row for the `vector` extension.
