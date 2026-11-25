![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
[![linting: pylint](https://img.shields.io/badge/linting-pylint-yellowgreen)](https://github.com/pylint-dev/pylint)
![GitHub](https://img.shields.io/badge/github-%23121011.svg?style=for-the-badge&logo=github&logoColor=white)
# Class

## Purpose


## Prerequisites
All of these prerequisites can be installed and managed via a package manager (see Package Managers below):
* [Python](https://www.python.org/) (3.13)
* [Make](https://www.gnu.org/software/make/)
* [Git Command Line Client](https://git-scm.com/downloads)
* [UV](https://docs.astral.sh/uv/)
* [Terraform](https://www.hashicorp.com/en/products/terraform)

### Package managers
The following are the recommended package managers for local development platforms:
* MacOS: [Homebrew](https://brew.sh/)
* Windows:[Chocolatey](https://chocolatey.org/)
* Linux: [Homebrew](https://brew.sh/)
  * Many Linux distros come with their own package managers built-in (`yum`, `apt-get`, etc.), but Homebrew will usually have all the required up-to-date versions of required dependencies.

## Setup
* Clone repository:
* At project root, run the following commands:
  * Set up the environment and install the packages: `./setup.sh`
  * Connect to the Virtual environment: `source ./venv/bin/activate`

## Local development
Run the following `make` targets at the root of the directory:

| target       | description                                                                   |
|--------------|-------------------------------------------------------------------------------|
| install      | Initial installation of all dependencies                                      |
| update       | Updates dependencies. Run this if you've made any changes to the `Pipfile`    |
| test         | Runs all unit tests and displays the test coverage report if all tests pass   |
| lint         | Runs linting on project                                                       |
| infra-plan   | Runs `terraform plan` for infrastructure resources                            |
| run-flask    | Runs the application locally in a non-Dockerized environment                  |
| build-docker | Starts a local docker registry, builds and pushes a local docker image        |
| run-docker   | Runs the project inside of a docker container                                 |
| shutdown     | Shuts down and removes from registry all running containers, removes registry |
| bounce       | Executes `shutdown` and then `run-docker`                                     |

## Resetting Virtual Environment
If for any reason you need to resent venv, execute the following commands:
* Disconnect from the virtual environment: `deactivate`
* Reset the project: `./reset.sh`

## Development and Distribution
* After making changes that require new dependencies, run `make update`
* To ensure that the code meets minimum Python Code requirements, run `make lint` and correct any deficiencies.
* To ensure minimum code coverage, run `make test`
* To contribute changes, put new code into a separate branch, push and create a Pull Request for review.
* Once changes have been approved:
  * Create a new git tag:
  * Update the version using semantic versioning:
    * **Major**: Increment this if introducing changes that makes breaking changes to existing interfaces
      * When this is incremented, both `Minor` and `Patch` are set to `0`
    * **Minor**: Increment this if adding new functionality that does *not* affect existing interfaces
      * When this is incremented, `patch` is set to `0`
    * **Patch**: Increment this when *only* addressing issues
  * Update the `version` value in `build.py` to the same one as specified in the Git tag
  * Update the `version` value in `Makefile` to match the Git tag
  * Run `make dist` to distribute the code to where it needs to be.