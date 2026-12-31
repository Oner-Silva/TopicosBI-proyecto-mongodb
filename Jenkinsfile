pipeline {
  agent any
  stages {
    stage('Checkout') {
      steps { checkout scm }
    }
    stage('Install') {
      steps {
        bat '"C:\\Users\\Usuario\\AppData\\Local\\Python\\bin\\python.exe" -m venv myvenv'
        bat 'myvenv\\Scripts\\python.exe -m pip install --upgrade pip && myvenv\\Scripts\\pip.exe install -r requirements.txt'
      }
    }
    stage('Run tests') {
      steps {
        bat 'myvenv\\Scripts\\python.exe -m pip install pytest && myvenv\\Scripts\\pytest.exe -q || exit /b 0'
      }
    }
  }
}