
pipeline {
    agent any

    options {
        skipDefaultCheckout()
    }

    environment {
        REGISTRY = "localhost:5000"
        IMAGE_NAME = "abh-app"

        PYTHON = "C:\\Users\\sures\\AppData\\Local\\Python\\pythoncore-3.15-64\\python.exe"

        DOCKER = "C:\\Users\\sures\\AppData\\Local\\Programs\\DockerDesktop\\resources\\bin\\docker.exe"
    }

    stages {

        stage('1. Checkout Code') {
            steps {
                checkout scm
            }
        }

        stage('2. Application Build and Test') {
            steps {
                bat '"%PYTHON%" test.py'
            }
        }

        stage('3. Build and Tag Docker Image') {
            steps {
                bat '"%DOCKER%" version'
                bat '"%DOCKER%" build -t %REGISTRY%/%IMAGE_NAME%:%BUILD_NUMBER% .'
            }
        }

        stage('4. Push Image to Registry') {
            steps {
                bat '"%DOCKER%" push %REGISTRY%/%IMAGE_NAME%:%BUILD_NUMBER%'
            }
        }
    }

    post {
        success {
            echo "Pipeline succeeded! Image ${REGISTRY}/${IMAGE_NAME}:${BUILD_NUMBER}"
        }

        failure {
            echo "Pipeline failed. Check Console Output."
        }
    }
}
