// Nightly UI regression for the AutomationExercise framework.
// Needs the Jenkins "Allure" plugin and Python 3.10+ with Chrome on the agent.
pipeline {
    agent any

    triggers { cron('H 1 * * *') }   // every night around 1 AM

    parameters {
        choice(name: 'BROWSER', choices: ['chrome', 'firefox', 'edge'], description: 'Browser to run in')
        choice(name: 'SUITE', choices: ['regression', 'smoke', 'e2e'], description: 'pytest marker to run')
        string(name: 'WORKERS', defaultValue: '4', description: 'Parallel workers (pytest-xdist)')
    }

    stages {
        stage('Checkout') {
            steps { checkout scm }
        }
        stage('Install dependencies') {
            steps {
                sh 'python3 -m venv venv'
                sh '. venv/bin/activate && pip install -r requirements.txt'
            }
        }
        stage('Run tests') {
            steps {
                sh '. venv/bin/activate && pytest -m ${SUITE} --browser ${BROWSER} --headless -n ${WORKERS}'
            }
        }
    }

    post {
        always {
            allure includeProperties: false, results: [[path: 'reports/allure-results']]
            archiveArtifacts artifacts: 'reports/**, logs/**', allowEmptyArchive: true
        }
    }
}
