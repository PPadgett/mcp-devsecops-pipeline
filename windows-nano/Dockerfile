# .NET 9 SDK on Nano Server LTSC 2025 with PowerShell 7
FROM mcr.microsoft.com/dotnet/sdk:9.0-nanoserver-ltsc2025

SHELL ["cmd", "/S", "/C"]

# Add latest GA PowerShell (update if needed)
ARG PWSH_VERSION=7.5.2
RUN curl.exe -L -o C:\pwsh.zip https://github.com/PowerShell/PowerShell/releases/download/v%PWSH_VERSION%/PowerShell-%PWSH_VERSION%-win-x64.zip && mkdir C:\pwsh && tar.exe -xf C:\pwsh.zip -C C:\pwsh && del C:\pwsh.zip

# Set PATH
ENV PATH="C:\pwsh;C:\Program Files\dotnet;C:\Windows\System32;C:\Windows"

# Default shell
CMD ["pwsh"]


