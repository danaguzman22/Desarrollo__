from flask import Blueprint, send_file, request, jsonify
from app.services import AlumnoService

ficha_alumno_bp = Blueprint('ficha_alumno', __name__)

@ficha_alumno_bp.route('/ficha_alumno/<int:id>', methods=['GET'])
def ficha_alumno(id: int):
    formato = request.args.get('formato', 'pdf') 

    if formato == 'pdf':
        pdf_io = AlumnoService.generar_ficha_alumno(id, 'pdf')
        return send_file(pdf_io, mimetype='application/pdf', as_attachment=False)

    elif formato == 'json':
        data = AlumnoService.generar_ficha_alumno(id, 'json')
        return jsonify(data), 200

    return jsonify({"error": "Formato no soportado"}), 400
