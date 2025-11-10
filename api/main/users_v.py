# coding:utf-8
__author__ = "ila"

from flask import session, jsonify, request

from . import main_bp
from utils.codes import *
from api.models.user_model import users
from utils.jwt_auth import Auth
from utils import message as mes


@main_bp.route("/python56316v4v/users/login", methods=['GET',"POST"])
def python56316v4v_users_login():
    if request.method == 'GET' or request.method == 'POST':
        msg = {'code': normal_code, 'msg': 'success'}
        req_dict = session.get("req_dict")

        datas = users.getbyparams(users, users, req_dict)
        if not datas:
            msg['code'] = password_error_code
            msg['msg'] = 'Login失败'
            return jsonify(msg)

        req_dict['id'] = datas[0].get('id')
        return Auth.authenticate(Auth, users, req_dict)


@main_bp.route("/python56316v4v/users/register", methods=['POST'])
def python56316v4v_users_register():
    if request.method == 'POST':
        msg = {'code': normal_code, 'msg': 'success'}
        req_dict = session.get("req_dict")

        error = users.createbyreq(users, users, req_dict)
        if error!=None and error is Exception:
            msg['code'] = crud_error_code
            msg['msg'] = error
        else:
            msg['data'] = error
        return jsonify(msg)

@main_bp.route("/python56316v4v/users/session", methods=['GET'])
def python56316v4v_users_session():
    '''
    '''
    if request.method == 'GET':
        msg = {"code": normal_code, "data": {}}

        req_dict={"id":session.get('params').get("id")}
        msg['data']  = users.getbyparams(users, users, req_dict)[0]
        return jsonify(msg)

@main_bp.route("/python56316v4v/users/logout", methods=['POST'])
def python56316v4v_users_logout():
    if request.method == 'POST':
        msg = {
            "msg": "Exit successful",
            "code": 0
        }
        req_dict = session.get("req_dict")

        return jsonify(msg)

@main_bp.route("/python56316v4v/users/page", methods=['GET'])
def python56316v4v_users_page():
    '''
    获取
    :return:
    '''
    if request.method == 'GET':
        msg = {"code": normal_code, "msg": "success", "data": {}, "pagination": {}}
        req_dict = session.get('req_dict')
        msg['data']['list'], msg['pagination']['page'], msg['pagination']['pages'], msg['pagination']['total'], \
        msg['pagination']['limit'] = users.page(users, users, req_dict)
        return jsonify(msg)


@main_bp.route("/python56316v4v/users/info/<id>", methods=['GET'])
def python56316v4v_users_info(id):
    '''
    '''
    if request.method == 'GET':
        msg = {"code": normal_code, "msg": "success", "data": {}}

        data= users.getbyid(users, users, int(id))
        if len(data)>0:
            msg['data'] =data[0]
        return jsonify(msg)


@main_bp.route("/python56316v4v/users/save", methods=['POST'])
def python56316v4v_users_save():
    '''
    创建订单信息
    :return:
    '''
    request.operation = "创建${comments}"
    if request.method == 'POST':
        msg = {"code": normal_code}

        req_dict = session.get('req_dict')

        if users.count(users, users, {"userName":req_dict["userName"]})>0:
            msg['code'] = crud_error_code
            msg['msg'] = "Account已存在"
            return jsonify(msg)

        error = users.createbyreq(users, users, req_dict)
        if error!=None and error is Exception:
            msg['code'] = crud_error_code
            msg['msg'] = error
        else:
            msg['data'] = error
        return jsonify(msg)


@main_bp.route("/python56316v4v/users/update", methods=['POST'])
def python56316v4v_users_update():
    '''
    Update order information
    Here to update the payment status
    :return:
    '''
    request.operation = "更新${comments}"
    if request.method == 'POST':
        msg = {"code": normal_code, "msg": "success", "data": {}}

        req_dict = session.get('req_dict')

        if req_dict.get("mima") and req_dict.get("password"):
            if "mima" not  in users.__table__.columns :
                del req_dict["mima"]
            if  "password" not  in users.__table__.columns :
                del req_dict["password"]

        error = users.updatebyparams(users, users, req_dict)
        if error != None:
            msg['code'] = crud_error_code
            msg['msg'] = mes.crud_error_code
        return jsonify(msg)


@main_bp.route("/python56316v4v/users/delete", methods=['POST'])
def python56316v4v_users_delete():
    '''
    Delete order information
    :return:
    '''
    request.operation = "Delete${comments}"
    if request.method == 'POST':
        msg = {"code": normal_code, "msg": "success", "data": {}}

        req_dict = session.get('req_dict')
        error = users.delete(
            users,
            req_dict
        )
        if error != None:
            msg['code'] = crud_error_code
            msg['msg'] = mes.crud_error_code
        return jsonify(msg)
