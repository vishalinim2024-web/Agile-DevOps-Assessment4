pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                git branch: 'main',
                    url: 'https://github.com/vishalinim2024-web/Agile-DevOps-Assessment4.git'
            }
        }

        stage('Run Development Program') {
            steps {
                bat 'python DigitalWallet.py'
            }
        }

        stage('Run QA Tests') {
            steps {
                bat 'python WalletSecurityQA.py'
            }
        }

    }

    post {
        success {
            echo 'Digital Wallet Pipeline - SUCCESS'
        }

        failure {
            echo 'Digital Wallet Pipeline - FAILED'
        }
    }
}