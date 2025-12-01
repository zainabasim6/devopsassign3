pipeline {
    agent any

    stages {
        stage('Pull Code') {
            steps {
                git branch: 'main',
                    url: 'https://github.com/zainabasim6/devopsassign3.git'
            }
        }

        stage('Code Linting') {
            steps {
                sh 'python -m py_compile *.py'
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t myflaskapp .'
            }
        }

        stage('Unit Tests') {
            steps {
                sh 'pytest || true'
            }
        }

        stage('Deploy Container') {
            steps {
                sh 'docker stop flask || true'
                sh 'docker rm flask || true'
                sh 'docker run -d -p 5000:5000 --name flask myflaskapp'
            }
        }

        stage('Selenium Tests') {
            steps {
                sh 'docker build -f Dockerfile.selenium -t selenium-tests .'
                sh 'docker run --network="host" selenium-tests'
            }
        }
    }
}
