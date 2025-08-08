#!/bin/bash

# Unified CI/CD Pipeline Setup Script
# This script helps configure the unified pipeline for different CI/CD platforms

set -euo pipefail

# Color codes for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Configuration
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"
PIPELINE_DIR="$PROJECT_ROOT"

# Default values
PLATFORM=""
PROJECT_NAME=""
REGISTRY=""
SKIP_PROMPTS=false
DRY_RUN=false

# Function to print colored output
print_status() {
    echo -e "${GREEN}✅ $1${NC}"
}

print_warning() {
    echo -e "${YELLOW}⚠️ $1${NC}"
}

print_error() {
    echo -e "${RED}❌ $1${NC}"
}

print_info() {
    echo -e "${BLUE}ℹ️ $1${NC}"
}

# Function to display usage
usage() {
    cat << EOF
🚀 Unified CI/CD Pipeline Setup Script

Usage: $0 [OPTIONS]

Options:
    -p, --platform PLATFORM    CI/CD platform (github|gitlab|azure|jenkins)
    -n, --name PROJECT_NAME     Project name
    -r, --registry REGISTRY     Container registry URL
    -y, --yes                   Skip confirmation prompts
    -d, --dry-run              Show what would be done without making changes
    -h, --help                 Display this help message

Examples:
    $0 --platform github --name my-app --registry ghcr.io/myorg
    $0 -p gitlab -n my-service -r registry.gitlab.com/mygroup
    $0 --platform azure --dry-run

Supported Platforms:
    github    - GitHub Actions
    gitlab    - GitLab CI/CD
    azure     - Azure DevOps Pipelines
    jenkins   - Jenkins Pipeline

EOF
}

# Function to detect project type
detect_project_type() {
    local project_types=()
    
    print_info "Analyzing project structure..."
    
    # Check for different code types
    if find . -maxdepth 3 -name "*.py" -o -name "requirements.txt" -o -name "pyproject.toml" | head -1 | grep -q .; then
        project_types+=("python")
        print_status "Detected Python project"
    fi
    
    if find . -maxdepth 3 -name "*.js" -o -name "*.ts" -o -name "package.json" | head -1 | grep -q .; then
        project_types+=("nodejs")
        print_status "Detected Node.js project"
    fi
    
    if find . -maxdepth 3 -name "*.java" -o -name "pom.xml" -o -name "build.gradle" | head -1 | grep -q .; then
        project_types+=("java")
        print_status "Detected Java project"
    fi
    
    if find . -maxdepth 3 -name "*.cs" -o -name "*.csproj" -o -name "*.sln" | head -1 | grep -q .; then
        project_types+=("dotnet")
        print_status "Detected .NET project"
    fi
    
    if find . -maxdepth 3 -name "*.go" -o -name "go.mod" | head -1 | grep -q .; then
        project_types+=("golang")
        print_status "Detected Go project"
    fi
    
    if find . -maxdepth 3 -name "*.tf" -o -name "*.tfvars" | head -1 | grep -q .; then
        project_types+=("terraform")
        print_status "Detected Terraform infrastructure"
    fi
    
    if find . -maxdepth 3 -name "*.md" -o -name "mkdocs.yml" -o -name "docs/" | head -1 | grep -q .; then
        project_types+=("docs")
        print_status "Detected documentation"
    fi
    
    if [[ ${#project_types[@]} -eq 0 ]]; then
        print_warning "No recognized project types found"
        project_types+=("generic")
    fi
    
    echo "${project_types[@]}"
}

# Function to prompt for input
prompt_input() {
    local prompt="$1"
    local default="$2"
    local variable="$3"
    
    if [[ "$SKIP_PROMPTS" == "true" && -n "$default" ]]; then
        eval "$variable=\"$default\""
        return
    fi
    
    read -p "$prompt [$default]: " input
    eval "$variable=\"\${input:-$default}\""
}

# Function to validate platform
validate_platform() {
    case "$1" in
        github|gitlab|azure|jenkins)
            return 0
            ;;
        *)
            print_error "Invalid platform: $1"
            print_info "Supported platforms: github, gitlab, azure, jenkins"
            return 1
            ;;
    esac
}

# Function to setup GitHub Actions
setup_github() {
    local target_dir=".github/workflows"
    local source_file="$PIPELINE_DIR/.github/workflows/unified-cicd-pipeline.yml"
    local target_file="$target_dir/unified-cicd-pipeline.yml"
    
    print_info "Setting up GitHub Actions..."
    
    if [[ "$DRY_RUN" == "true" ]]; then
        print_info "Would create: $target_file"
        return
    fi
    
    # Create directory
    mkdir -p "$target_dir"
    
    # Copy pipeline file
    if [[ -f "$source_file" ]]; then
        cp "$source_file" "$target_file"
        print_status "Copied GitHub Actions workflow"
    else
        print_error "Source file not found: $source_file"
        return 1
    fi
    
    # Update configuration
    if [[ -n "$PROJECT_NAME" ]]; then
        sed -i.bak "s/unified-pipeline/$PROJECT_NAME/g" "$target_file"
    fi
    
    if [[ -n "$REGISTRY" ]]; then
        sed -i.bak "s/ghcr.io/$REGISTRY/g" "$target_file"
    fi
    
    # Clean up backup files
    rm -f "$target_file.bak"
    
    print_status "GitHub Actions setup complete"
    print_info "Next steps:"
    print_info "1. Configure secrets in GitHub repository settings"
    print_info "2. Push changes to trigger the pipeline"
}

# Function to setup GitLab CI/CD
setup_gitlab() {
    local target_file=".gitlab-ci.yml"
    local source_file="$PIPELINE_DIR/.gitlab-ci.yml"
    
    print_info "Setting up GitLab CI/CD..."
    
    if [[ "$DRY_RUN" == "true" ]]; then
        print_info "Would create: $target_file"
        return
    fi
    
    # Copy pipeline file
    if [[ -f "$source_file" ]]; then
        cp "$source_file" "$target_file"
        print_status "Copied GitLab CI/CD configuration"
    else
        print_error "Source file not found: $source_file"
        return 1
    fi
    
    # Update configuration
    if [[ -n "$PROJECT_NAME" ]]; then
        sed -i.bak "s/unified-pipeline/$PROJECT_NAME/g" "$target_file"
    fi
    
    if [[ -n "$REGISTRY" ]]; then
        sed -i.bak "s/registry.gitlab.com/$REGISTRY/g" "$target_file"
    fi
    
    # Clean up backup files
    rm -f "$target_file.bak"
    
    print_status "GitLab CI/CD setup complete"
    print_info "Next steps:"
    print_info "1. Configure CI/CD variables in GitLab project settings"
    print_info "2. Push changes to trigger the pipeline"
}

# Function to setup Azure DevOps
setup_azure() {
    local target_file="azure-pipelines.yml"
    local source_file="$PIPELINE_DIR/azure-pipelines.yml"
    
    print_info "Setting up Azure DevOps..."
    
    if [[ "$DRY_RUN" == "true" ]]; then
        print_info "Would create: $target_file"
        return
    fi
    
    # Copy pipeline file
    if [[ -f "$source_file" ]]; then
        cp "$source_file" "$target_file"
        print_status "Copied Azure DevOps pipeline"
    else
        print_error "Source file not found: $source_file"
        return 1
    fi
    
    # Update configuration
    if [[ -n "$PROJECT_NAME" ]]; then
        sed -i.bak "s/unified-pipeline/$PROJECT_NAME/g" "$target_file"
    fi
    
    if [[ -n "$REGISTRY" ]]; then
        sed -i.bak "s/your-registry.azurecr.io/$REGISTRY/g" "$target_file"
    fi
    
    # Clean up backup files
    rm -f "$target_file.bak"
    
    print_status "Azure DevOps setup complete"
    print_info "Next steps:"
    print_info "1. Create a new pipeline in Azure DevOps"
    print_info "2. Configure pipeline variables and service connections"
}

# Function to setup Jenkins
setup_jenkins() {
    local target_file="Jenkinsfile"
    local source_file="$PIPELINE_DIR/Jenkinsfile"
    
    print_info "Setting up Jenkins..."
    
    if [[ "$DRY_RUN" == "true" ]]; then
        print_info "Would create: $target_file"
        return
    fi
    
    # Copy pipeline file
    if [[ -f "$source_file" ]]; then
        cp "$source_file" "$target_file"
        print_status "Copied Jenkins pipeline"
    else
        print_error "Source file not found: $source_file"
        return 1
    fi
    
    # Update configuration
    if [[ -n "$PROJECT_NAME" ]]; then
        sed -i.bak "s/unified-pipeline/$PROJECT_NAME/g" "$target_file"
    fi
    
    if [[ -n "$REGISTRY" ]]; then
        sed -i.bak "s/your-registry.docker.io/$REGISTRY/g" "$target_file"
    fi
    
    # Clean up backup files
    rm -f "$target_file.bak"
    
    print_status "Jenkins setup complete"
    print_info "Next steps:"
    print_info "1. Create a new multibranch pipeline in Jenkins"
    print_info "2. Configure credentials and global tools"
}

# Function to setup Docker configuration
setup_docker() {
    print_info "Setting up Docker configuration..."
    
    local docker_dir="docker"
    local compose_files=("docker-compose.yml" "docker-compose.test.yml")
    
    if [[ "$DRY_RUN" == "true" ]]; then
        print_info "Would create Docker configuration files"
        return
    fi
    
    # Create docker directory
    mkdir -p "$docker_dir"
    
    # Copy Docker compose files
    for file in "${compose_files[@]}"; do
        local source_file="$PIPELINE_DIR/$file"
        if [[ -f "$source_file" ]]; then
            cp "$source_file" "."
            print_status "Copied $file"
        fi
    done
    
    # Create basic Dockerfiles if they don't exist
    create_dockerfile_if_needed
    
    print_status "Docker configuration setup complete"
}

# Function to create basic Dockerfile
create_dockerfile_if_needed() {
    if [[ -f "Dockerfile" ]]; then
        print_info "Dockerfile already exists, skipping creation"
        return
    fi
    
    local project_types
    project_types=$(detect_project_type)
    
    if [[ "$project_types" == *"python"* ]]; then
        cat > Dockerfile << 'EOF'
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["python", "app.py"]
EOF
        print_status "Created Python Dockerfile"
    elif [[ "$project_types" == *"nodejs"* ]]; then
        cat > Dockerfile << 'EOF'
FROM node:18-alpine

WORKDIR /app

COPY package*.json ./
RUN npm ci --only=production

COPY . .

EXPOSE 3000

CMD ["npm", "start"]
EOF
        print_status "Created Node.js Dockerfile"
    fi
}

# Function to create configuration templates
create_config_templates() {
    print_info "Creating configuration templates..."
    
    if [[ "$DRY_RUN" == "true" ]]; then
        print_info "Would create configuration templates"
        return
    fi
    
    # Create .editorconfig
    if [[ ! -f ".editorconfig" ]]; then
        cat > .editorconfig << 'EOF'
root = true

[*]
charset = utf-8
end_of_line = lf
insert_final_newline = true
trim_trailing_whitespace = true
indent_style = space
indent_size = 2

[*.{py,pyi}]
indent_size = 4

[*.md]
trim_trailing_whitespace = false

[Makefile]
indent_style = tab
EOF
        print_status "Created .editorconfig"
    fi
    
    # Create .gitignore additions
    local gitignore_additions=".pipeline-cache
.terraform/
*.tfstate
*.tfstate.backup
coverage.xml
test-results/
*.log"
    
    if [[ -f ".gitignore" ]]; then
        echo "$gitignore_additions" >> .gitignore
        print_status "Updated .gitignore"
    else
        echo "$gitignore_additions" > .gitignore
        print_status "Created .gitignore"
    fi
}

# Function to display summary
display_summary() {
    print_info "Setup Summary:"
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo "Platform: $PLATFORM"
    echo "Project: $PROJECT_NAME"
    echo "Registry: $REGISTRY"
    
    local project_types
    project_types=$(detect_project_type)
    echo "Detected Types: $project_types"
    
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    
    if [[ "$DRY_RUN" != "true" ]]; then
        print_status "Pipeline setup completed successfully!"
        print_info "Remember to:"
        print_info "1. Configure secrets and variables in your CI/CD platform"
        print_info "2. Review and customize the pipeline configuration"
        print_info "3. Commit and push changes to trigger the pipeline"
    else
        print_info "Dry run completed - no changes made"
    fi
}

# Parse command line arguments
while [[ $# -gt 0 ]]; do
    case $1 in
        -p|--platform)
            PLATFORM="$2"
            shift 2
            ;;
        -n|--name)
            PROJECT_NAME="$2"
            shift 2
            ;;
        -r|--registry)
            REGISTRY="$2"
            shift 2
            ;;
        -y|--yes)
            SKIP_PROMPTS=true
            shift
            ;;
        -d|--dry-run)
            DRY_RUN=true
            shift
            ;;
        -h|--help)
            usage
            exit 0
            ;;
        *)
            print_error "Unknown option: $1"
            usage
            exit 1
            ;;
    esac
done

# Main execution
main() {
    echo "🚀 Unified CI/CD Pipeline Setup"
    echo "================================="
    
    # Detect project types
    detect_project_type > /dev/null
    
    # Prompt for platform if not provided
    if [[ -z "$PLATFORM" ]]; then
        prompt_input "Enter CI/CD platform (github/gitlab/azure/jenkins)" "github" "PLATFORM"
    fi
    
    # Validate platform
    if ! validate_platform "$PLATFORM"; then
        exit 1
    fi
    
    # Prompt for project name if not provided
    if [[ -z "$PROJECT_NAME" ]]; then
        local default_name
        default_name=$(basename "$(pwd)")
        prompt_input "Enter project name" "$default_name" "PROJECT_NAME"
    fi
    
    # Prompt for registry if not provided
    if [[ -z "$REGISTRY" ]]; then
        local default_registry
        case "$PLATFORM" in
            github) default_registry="ghcr.io" ;;
            gitlab) default_registry="registry.gitlab.com" ;;
            azure) default_registry="your-registry.azurecr.io" ;;
            jenkins) default_registry="docker.io" ;;
        esac
        prompt_input "Enter container registry" "$default_registry" "REGISTRY"
    fi
    
    # Setup based on platform
    case "$PLATFORM" in
        github) setup_github ;;
        gitlab) setup_gitlab ;;
        azure) setup_azure ;;
        jenkins) setup_jenkins ;;
    esac
    
    # Setup Docker configuration
    setup_docker
    
    # Create configuration templates
    create_config_templates
    
    # Display summary
    display_summary
}

# Execute main function
main
