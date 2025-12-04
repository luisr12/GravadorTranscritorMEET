"""
Main UI Module
Interface gráfica principal usando PyQt6
"""

import sys
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QLabel, QTextEdit, QComboBox, QSpinBox, QCheckBox,
    QTabWidget, QLineEdit, QFileDialog, QMessageBox, QGroupBox
)
from PyQt6.QtCore import Qt, QTimer, QThread, pyqtSignal
from PyQt6.QtGui import QFont, QColor, QIcon
from pathlib import Path
import logging

from src.meeting_recorder import MeetingRecorderApp

logger = logging.getLogger(__name__)


class RecorderThread(QThread):
    """Thread para executar transcrição em background"""
    finished = pyqtSignal(bool)
    transcript_ready = pyqtSignal(str)
    
    def __init__(self, app: MeetingRecorderApp):
        super().__init__()
        self.app = app
    
    def run(self):
        success = self.app.transcribe_last_recording()
        if success:
            # Emitir transcrição de forma thread-safe
            transcript = self.app.get_transcript()
            self.transcript_ready.emit(transcript)
        self.finished.emit(success)


class MainWindow(QMainWindow):
    """Janela principal da aplicação"""
    
    def __init__(self):
        super().__init__()
        self.app = MeetingRecorderApp()
        self.recorder_thread = None
        
        self.init_ui()
        self.setup_connections()
        
        # Timer para atualizar interface
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_status)
        self.timer.start(1000)
    
    def init_ui(self):
        """Inicializa a interface gráfica"""
        self.setWindowTitle("Meeting Recorder - Gravador de Reuniões")
        self.setGeometry(100, 100, 1000, 700)
        
        # Widget central
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout()
        
        # Abas
        tabs = QTabWidget()
        
        # Aba 1: Gravação
        recording_tab = self.create_recording_tab()
        tabs.addTab(recording_tab, "Gravação")
        
        # Aba 2: Configurações
        config_tab = self.create_config_tab()
        tabs.addTab(config_tab, "Configurações")
        
        main_layout.addWidget(tabs)
        central_widget.setLayout(main_layout)
    
    def create_recording_tab(self) -> QWidget:
        """Cria aba de gravação"""
        widget = QWidget()
        layout = QVBoxLayout()
        
        # Título da reunião
        title_layout = QHBoxLayout()
        title_layout.addWidget(QLabel("Título da Reunião:"))
        self.meeting_title_input = QLineEdit()
        self.meeting_title_input.setPlaceholderText("Ex: Sprint Planning")
        self.meeting_title_input.setText("Meeting")
        title_layout.addWidget(self.meeting_title_input)
        layout.addLayout(title_layout)
        
        # Controles de gravação
        control_layout = QHBoxLayout()
        
        self.btn_start = QPushButton("▶ Iniciar Gravação")
        self.btn_start.setFont(QFont("Arial", 12, QFont.Weight.Bold))
        self.btn_start.setStyleSheet("background-color: #4CAF50; color: white; padding: 10px;")
        self.btn_start.clicked.connect(self.start_recording)
        control_layout.addWidget(self.btn_start)
        
        self.btn_stop = QPushButton("⏹ Parar Gravação")
        self.btn_stop.setFont(QFont("Arial", 12, QFont.Weight.Bold))
        self.btn_stop.setStyleSheet("background-color: #f44336; color: white; padding: 10px;")
        self.btn_stop.setEnabled(False)
        self.btn_stop.clicked.connect(self.stop_recording)
        control_layout.addWidget(self.btn_stop)
        
        layout.addLayout(control_layout)
        
        # Info sobre captura de áudio do sistema
        loopback_device = self.app.device_manager.get_loopback_device()
        if loopback_device:
            info_label = QLabel(
                f"✅ Captura de áudio do sistema ativada\n"
                f"   Gravará: Microfone + {loopback_device.name}"
            )
            info_label.setStyleSheet("background-color: #e8f5e9; padding: 10px; border-radius: 5px;")
        else:
            info_label = QLabel(
                "⚠️ Nenhum dispositivo de loopback encontrado\n"
                "   Será gravado apenas áudio do microfone\n"
                "   Para capturar áudio do sistema, ative 'Stereo Mix' nas configurações de som do Windows"
            )
            info_label.setStyleSheet("background-color: #fff3e0; padding: 10px; border-radius: 5px;")
        layout.addWidget(info_label)
        
        # Status
        status_layout = QHBoxLayout()
        status_layout.addWidget(QLabel("Status:"))
        self.status_label = QLabel("Parado")
        self.status_label.setFont(QFont("Arial", 11, QFont.Weight.Bold))
        self.status_label.setStyleSheet("color: #ff6600;")
        status_layout.addWidget(self.status_label)
        status_layout.addStretch()
        layout.addLayout(status_layout)
        
        # Transcrição
        layout.addWidget(QLabel("Transcrição em Tempo Real:"))
        self.transcript_text = QTextEdit()
        self.transcript_text.setReadOnly(True)
        self.transcript_text.setFont(QFont("Courier", 10))
        layout.addWidget(self.transcript_text)
        
        # Botões de exportação
        export_layout = QHBoxLayout()
        
        self.btn_export_txt = QPushButton("💾 Exportar TXT")
        self.btn_export_txt.setEnabled(False)
        self.btn_export_txt.clicked.connect(self.export_txt)
        export_layout.addWidget(self.btn_export_txt)
        
        self.btn_export_json = QPushButton("💾 Exportar JSON")
        self.btn_export_json.setEnabled(False)
        self.btn_export_json.clicked.connect(self.export_json)
        export_layout.addWidget(self.btn_export_json)
        
        self.btn_open_folder = QPushButton("📁 Abrir Pasta")
        self.btn_open_folder.setEnabled(False)
        self.btn_open_folder.clicked.connect(self.open_meeting_folder)
        export_layout.addWidget(self.btn_open_folder)
        
        layout.addLayout(export_layout)
        
        widget.setLayout(layout)
        return widget
    
    def create_config_tab(self) -> QWidget:
        """Cria aba de configurações"""
        widget = QWidget()
        layout = QVBoxLayout()
        
        # Configurações de Áudio
        audio_group = QGroupBox("Configurações de Áudio")
        audio_layout = QVBoxLayout()
        
        device_layout = QHBoxLayout()
        device_layout.addWidget(QLabel("Dispositivo de Entrada:"))
        self.device_combo = QComboBox()
        self.refresh_devices()
        device_layout.addWidget(self.device_combo)
        audio_layout.addLayout(device_layout)
        
        sample_layout = QHBoxLayout()
        sample_layout.addWidget(QLabel("Taxa de Amostragem (Hz):"))
        self.sample_rate_spin = QSpinBox()
        self.sample_rate_spin.setMinimum(8000)
        self.sample_rate_spin.setMaximum(48000)
        self.sample_rate_spin.setValue(self.app.config.get('audio.sample_rate'))
        self.sample_rate_spin.setSingleStep(1000)
        sample_layout.addWidget(self.sample_rate_spin)
        sample_layout.addStretch()
        audio_layout.addLayout(sample_layout)
        
        layout.addWidget(audio_group)
        
        # Configurações de STT
        stt_group = QGroupBox("Configurações de Transcrição (Whisper Local)")
        stt_layout = QVBoxLayout()
        
        model_layout = QHBoxLayout()
        model_layout.addWidget(QLabel("Tamanho do Modelo:"))
        self.model_combo = QComboBox()
        self.model_combo.addItems([
            "tiny (39MB, mais rápido)",
            "base (140MB, recomendado)",
            "small (466MB, mais preciso)",
            "medium (769MB, muito preciso)",
            "large (2.9GB, máxima precisão)"
        ])
        self.model_combo.setCurrentIndex(1)  # "base" é padrão
        model_layout.addWidget(self.model_combo)
        model_layout.addStretch()
        stt_layout.addLayout(model_layout)
        
        info_label = QLabel("ℹ️ A transcrição é 100% offline. Primeira execução fará download do modelo.")
        info_label.setStyleSheet("color: #0066cc; font-size: 9pt;")
        stt_layout.addWidget(info_label)
        
        layout.addWidget(stt_group)
        
        # Configurações de Armazenamento
        storage_group = QGroupBox("Configurações de Armazenamento")
        storage_layout = QVBoxLayout()
        
        dir_layout = QHBoxLayout()
        dir_layout.addWidget(QLabel("Diretório de Gravações:"))
        self.dir_input = QLineEdit()
        self.dir_input.setText(self.app.config.get('storage.base_dir'))
        dir_layout.addWidget(self.dir_input)
        self.btn_browse = QPushButton("Procurar...")
        self.btn_browse.clicked.connect(self.browse_directory)
        dir_layout.addWidget(self.btn_browse)
        storage_layout.addLayout(dir_layout)
        
        layout.addWidget(storage_group)
        
        # Botão Salvar
        self.btn_save_config = QPushButton("💾 Salvar Configurações")
        self.btn_save_config.setStyleSheet("background-color: #2196F3; color: white; padding: 10px;")
        self.btn_save_config.clicked.connect(self.save_configuration)
        layout.addWidget(self.btn_save_config)
        
        layout.addStretch()
        widget.setLayout(layout)
        return widget
    
    def refresh_devices(self):
        """Atualiza lista de dispositivos de áudio"""
        self.device_combo.clear()
        devices = self.app.device_manager.get_input_devices()
        for device in devices:
            self.device_combo.addItem(f"{device.name} ({device.channels}ch)", device.device_id)
    
    def setup_connections(self):
        """Configura callbacks da aplicação"""
        self.app.set_callback('on_recording_started', self.on_recording_started)
        self.app.set_callback('on_recording_stopped', self.on_recording_stopped)
        self.app.set_callback('on_transcript_update', self.on_transcript_update)
    
    def start_recording(self):
        """Inicia gravação"""
        title = self.meeting_title_input.text()
        
        # Inicializar STT com modelo selecionado
        model_index = self.model_combo.currentIndex()
        model_names = ["tiny", "base", "small", "medium", "large"]
        selected_model = model_names[model_index] if model_index < len(model_names) else "base"
        
        if self.app.initialize_stt(model_name=selected_model):
            if self.app.start_recording(title):
                self.btn_start.setEnabled(False)
                self.btn_stop.setEnabled(True)
                self.meeting_title_input.setEnabled(False)
                self.model_combo.setEnabled(False)
            else:
                QMessageBox.critical(self, "Erro", "Falha ao iniciar gravação")
        else:
            QMessageBox.critical(self, "Erro", "Falha ao carregar modelo Whisper")
    
    def stop_recording(self):
        """Para gravação"""
        if self.app.stop_recording():
            self.btn_start.setEnabled(True)
            self.btn_stop.setEnabled(False)
            self.meeting_title_input.setEnabled(True)
            self.status_label.setText("Transcrevendo...")
            self.status_label.setStyleSheet("color: #2196F3;")
            
            # Executar transcrição em thread
            self.recorder_thread = RecorderThread(self.app)
            self.recorder_thread.transcript_ready.connect(self.on_transcript_ready, Qt.ConnectionType.QueuedConnection)
            self.recorder_thread.finished.connect(self.on_transcription_finished, Qt.ConnectionType.QueuedConnection)
            self.recorder_thread.start()
        else:
            QMessageBox.critical(self, "Erro", "Falha ao parar gravação")
    
    def on_transcript_ready(self, transcript: str):
        """Atualiza transcrição de forma thread-safe"""
        self.transcript_text.setText(transcript)
    def on_transcription_finished(self, success: bool):
        """Callback quando transcrição termina"""
        if success:
            self.status_label.setText("Pronto")
            self.status_label.setStyleSheet("color: #4CAF50;")
            self.btn_export_txt.setEnabled(True)
            self.btn_export_json.setEnabled(True)
            self.btn_open_folder.setEnabled(True)
            self.model_combo.setEnabled(True)
        else:
            QMessageBox.critical(self, "Erro", "Falha na transcrição")
            self.status_label.setStyleSheet("color: #f44336;")
            QMessageBox.critical(self, "Erro", "Falha ao transcrever áudio")
    
    def on_recording_started(self):
        """Callback quando gravação inicia"""
        self.status_label.setText("Gravando...")
        self.status_label.setStyleSheet("color: #f44336;")
        self.transcript_text.clear()
    
    def on_recording_stopped(self):
        """Callback quando gravação para"""
        pass
    
    def on_transcript_update(self, text: str):
        """Callback para atualização de transcrição"""
        self.transcript_text.setText(text)
    
    def update_status(self):
        """Atualiza status da aplicação"""
        if not self.app.is_recording and self.status_label.text() == "Gravando...":
            self.status_label.setText("Parado")
            self.status_label.setStyleSheet("color: #ff6600;")
    
    def export_txt(self):
        """Exporta transcrição em TXT"""
        if not self.app.current_meeting_dir:
            return
        
        file_path = self.app.current_meeting_dir / "transcript.txt"
        if file_path.exists():
            QMessageBox.information(self, "Sucesso", f"Transcrição salva em:\n{file_path}")
        else:
            QMessageBox.warning(self, "Aviso", "Arquivo não encontrado")
    
    def export_json(self):
        """Exporta transcrição em JSON"""
        if not self.app.current_meeting_dir:
            return
        
        file_path = self.app.current_meeting_dir / "transcript.json"
        if file_path.exists():
            QMessageBox.information(self, "Sucesso", f"Transcrição salva em:\n{file_path}")
        else:
            QMessageBox.warning(self, "Aviso", "Arquivo não encontrado")
    
    def open_meeting_folder(self):
        """Abre pasta da reunião no explorer"""
        if self.app.current_meeting_dir:
            import subprocess
            subprocess.Popen(f'explorer "{self.app.current_meeting_dir}"')
    
    def browse_directory(self):
        """Abre diálogo para selecionar diretório"""
        dir_path = QFileDialog.getExistingDirectory(self, "Selecione Diretório")
        if dir_path:
            self.dir_input.setText(dir_path)
    
    def save_configuration(self):
        """Salva configurações"""
        try:
            # Atualizar configurações
            self.app.config.set('audio.sample_rate', self.sample_rate_spin.value())
            self.app.config.set('storage.base_dir', self.dir_input.text())
            
            # Salvar modelo selecionado
            model_index = self.model_combo.currentIndex()
            model_names = ["tiny", "base", "small", "medium", "large"]
            selected_model = model_names[model_index] if model_index < len(model_names) else "base"
            self.app.config.set('stt.model_name', selected_model)
            
            self.app.config.save_config()
            QMessageBox.information(self, "Sucesso", "Configurações salvas com sucesso!")
        except Exception as e:
            QMessageBox.critical(self, "Erro", f"Erro ao salvar configurações:\n{str(e)}")


def main():
    """Função principal"""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == '__main__':
    main()
