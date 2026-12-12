pipeline {
    agent any

    options {
        skipDefaultCheckout(true)
        disableConcurrentBuilds()
        timeout(time: 30, unit: 'MINUTES')
    }

    environment {
        // Source code
        REPO_URL           = 'https://github.com/ValentinMorcillo/vmorcillo.git'
        REPO_BRANCH        = 'task/unit_3_practice'
        GIT_CREDENTIALS_ID = 'github-credentials'


        APP_IMAGE     = 'gprestes/the-internet'
        APP_CONTAINER = 'the-internet-app'
        APP_PORT      = '5000'
        TEST_APP_URL  = "http://localhost:${APP_PORT}"


        PYTHON_BIN  = 'python3.12'
        TEST_CONFIG = 'configs/test_data/configuration_local.json'


        PATH = "/usr/local/bin:/opt/homebrew/bin:${env.PATH}"
    }

    stages {
        stage('Preparation / SCM') {
            steps {
                deleteDir()
                git branch: env.REPO_BRANCH,
                    url: env.REPO_URL,
                    credentialsId: env.GIT_CREDENTIALS_ID
            }
        }

        stage('Cleanup') {
            steps {
                sh '''
                    docker stop "$APP_CONTAINER" || true
                    docker rm "$APP_CONTAINER" || true
                '''
            }
        }

        stage('Deployment') {
            steps {
                sh '''
                    docker pull "$APP_IMAGE"
                    docker run -d --name "$APP_CONTAINER" -p "$APP_PORT:5000" "$APP_IMAGE"
                '''
            }
        }

        stage('Health Verification') {
            steps {
                script {
                    timeout(time: 2, unit: 'MINUTES') {
                        waitUntil(initialRecurrencePeriod: 2000) {
                            def status = sh(
                                script: "curl -s -o /dev/null -w '%{http_code}' --max-time 5 ${env.TEST_APP_URL} || true",
                                returnStdout: true
                            ).trim()
                            echo "Health check HTTP status: ${status}"
                            return status == '200'
                        }
                    }
                }
            }
        }

        stage('Test Execution') {
            steps {
                withCredentials([
                    usernamePassword(credentialsId: 'basic-auth-credentials',
                                     usernameVariable: 'BASIC_AUTH_USER',
                                     passwordVariable: 'BASIC_AUTH_PASSWORD'),
                    usernamePassword(credentialsId: 'test-user-credentials',
                                     usernameVariable: 'TEST_USER',
                                     passwordVariable: 'TEST_PASSWORD')
                ]) {
                    sh '''
                        "$PYTHON_BIN" -m venv venv
                        venv/bin/pip install --quiet -r requirements.txt
                        venv/bin/playwright install chromium
                        venv/bin/pytest --headless --config "$TEST_CONFIG" --junitxml=reports/junit.xml
                    '''
                }
            }
            post {
                always {
                    junit allowEmptyResults: true, testResults: 'reports/junit.xml'
                }
            }
        }
    }

    post {

        always {
            sh '''
                docker logs --tail 30 "$APP_CONTAINER" || true
                docker stop "$APP_CONTAINER" || true
                docker rm "$APP_CONTAINER" || true
            '''
        }
    }
}