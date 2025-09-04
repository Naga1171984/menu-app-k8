pipeline {
  agent any

  environment {
    SONARQUBE = 'SonarQube'
    SONAR_TOKEN = credentials('sonar-token')
    KUBE_CONFIG = credentials('kubeconfig')
    K8S_NAMESPACE = "menuapp"
  }

  stages {
    stage('Checkout') {
      steps { checkout scm }
    }

    stage('SonarQube Analysis') {
      steps {
        withSonarQubeEnv("${SONARQUBE}") {
          sh '''
            sonar-scanner               -Dsonar.projectKey=menu_app               -Dsonar.sources=.               -Dsonar.host.url=$SONAR_HOST_URL               -Dsonar.login=$SONAR_TOKEN
          '''
        }
      }
    }

    stage('Quality Gate') {
      steps {
        timeout(time: 2, unit: 'MINUTES') {
          waitForQualityGate abortPipeline: true
        }
      }
    }

    stage('Build Docker Image in Minikube') {
      steps {
        sh '''
          eval $(minikube docker-env)
          docker build -t menu-app:${BUILD_NUMBER} .
        '''
      }
    }

    stage('Deploy to Minikube') {
      steps {
        sh '''
          sed -i "s#IMAGE_PLACEHOLDER#menu-app:${BUILD_NUMBER}#g" k8s/app-deployment.yaml
          kubectl create namespace ${K8S_NAMESPACE} --dry-run=client -o yaml | kubectl apply -f -
          kubectl -n ${K8S_NAMESPACE} apply -f k8s/
        '''
      }
    }
  }
}
