pipeline {
    agent any

    triggers {
        pollSCM('H/5 * * * *')
    }

    stages {
        stage('Setup') {
            steps {
                sh 'python3 -m venv .venv'
                sh '.venv/bin/pip install -r requirements.txt'
            }
        }
        stage('Lint') {
            steps {
                sh '.venv/bin/ruff check .'
                sh '.venv/bin/ruff format --check .'
            }
        }
        stage('Test') {
            steps {
                sh '.venv/bin/pytest -v --junitxml=report.xml --cov=logtools --cov=bench --cov-report=term-missing --cov-fail-under=80'
            }
        }
    }

    post {
        always {
            junit testResults: 'report.xml', allowEmptyResults: true
            archiveArtifacts artifacts: 'report.xml', allowEmptyArchive: true
        }
    }
}