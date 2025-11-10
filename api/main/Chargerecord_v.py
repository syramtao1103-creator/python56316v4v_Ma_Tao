# coding:utf-8
__author__ = "ila"

import logging, os, json, configparser
import time
import numbers
import requests
from werkzeug.utils import redirect

from flask import request, jsonify,session
from sqlalchemy.sql import func,and_,or_,case
from sqlalchemy import cast, Integer,Float
from api.models.brush_model import *
from . import main_bp
from utils.codes import *
from utils.jwt_auth import Auth
from configs import configs
from utils.helper import *
import random
import smtplib
from email.mime.text import MIMEText
from email.utils import formataddr
from email.header import Header
from utils.baidubce_api import BaiDuBce
from api.models.config_model import config
# register接口
@main_bp.route("/python56316v4v/chargerecord/register", methods=['POST'])
def python56316v4v_chargerecord_register():
    if request.method == 'POST':#post请求
        msg = {'code': normal_code, 'message': 'success', 'data': [{}]}
        req_dict = session.get("req_dict")


        #创建新User数据
        error = chargerecord.createbyreq(chargerecord, chargerecord, req_dict)
        if error!=None and error is Exception:
            msg['code'] = crud_error_code
            msg['msg'] = "The user you are trying to register already exists"
        else:
            msg['data'] = error
        #return结果
        return jsonify(msg)

# Login接口
@main_bp.route("/python56316v4v/chargerecord/login", methods=['GET','POST'])
def python56316v4v_chargerecord_login():
    if request.method == 'GET' or request.method == 'POST':#get、post请求
        msg = {"code": normal_code, "msg": "success", "data": {}}
        #Obtain the User Name and Password parameters
        req_dict = session.get("req_dict")
        req_model = session.get("req_dict")
        try:
            del req_model['role']
        except:
            pass
        #根据User Name获取User数据
        datas = chargerecord.getbyparams(chargerecord, chargerecord, req_model)
        if not datas:#如果为空则代表AccountThe password is incorrect or the user does not exist
            msg['code'] = password_error_code
            msg['msg']='The password is incorrect or the user does not exist'
            return jsonify(msg)


        req_dict['id'] = datas[0].get('id')
        try:
            del req_dict['mima']
        except:
            pass
        #新建User缓存数据并return结果
        return Auth.authenticate(Auth, chargerecord, req_dict)



# 登出接口
@main_bp.route("/python56316v4v/chargerecord/logout", methods=['POST'])
def python56316v4v_chargerecord_logout():
    if request.method == 'POST':#post请求
        msg = {
            "msg": "Exit successful",
            "code": 0
        }
        req_dict = session.get("req_dict")

        return jsonify(msg)

# resetPassword接口
@main_bp.route("/python56316v4v/chargerecord/resetPass", methods=['POST'])
def python56316v4v_chargerecord_resetpass():
    if request.method == 'POST':#post请求
        msg = {"code": normal_code, "msg": "success"}
        #获取传递的参数
        req_dict = session.get("req_dict")

        if req_dict.get('mima') != None:
            req_dict['mima'] = '123456'
        #更新reset后的Password
        error = chargerecord.updatebyparams(chargerecord, chargerecord, req_dict)

        if error != None:
            msg['code'] = crud_error_code
            msg['msg'] = error
        else:
            msg['msg'] = 'The password has been reset to: 123456'
        return jsonify(msg)

# 获取会话信息接口
@main_bp.route("/python56316v4v/chargerecord/session", methods=['GET'])
def python56316v4v_chargerecord_session():
    if request.method == 'GET':#get请求
        msg = {"code": normal_code, "data": {}}
        #获取token里的id，查找对应的User数据return
        req_dict={"id":session.get('params').get("id")}
        msg['data']  = chargerecord.getbyparams(chargerecord, chargerecord, req_dict)[0]

        return jsonify(msg)

# Classification Interface (Backend)（后端）
@main_bp.route("/python56316v4v/chargerecord/page", methods=['GET'])
def python56316v4v_chargerecord_page():
    if request.method == 'GET':#get请求
        msg = {"code": normal_code, "msg": "success",  "data":{"currPage":1,"totalPage":1,"total":1,"pageSize":10,"list":[]}}
        #获取传递的参数
        req_dict = session.get("req_dict")
        userinfo = session.get("params")
        tableName=session.get("tableName")
        if tableName!="users" :
            mapping_str_to_object = {}
            for model in Base_model._decl_class_registry.values():
                if hasattr(model, '__tableName__'):
                    mapping_str_to_object[model.__tableName__] = model

            try:#YesNoHave administrator privileges
                __isAdmin__=mapping_str_to_object[tableName].__isAdmin__
            except:
                __isAdmin__=None

            if __isAdmin__!="Yes" and session.get("params")!=None:
                req_dict["userid"]=session.get("params").get("id")

        clause_args = []
        or_clauses = or_(*clause_args)
        #Query list data
        msg['data']['list'], msg['data']['currPage'], msg['data']['totalPage'], msg['data']['total'], \
        msg['data']['pageSize']  = chargerecord.page(chargerecord, chargerecord, req_dict, or_clauses)
        return jsonify(msg)


# 排序接口
@main_bp.route("/python56316v4v/chargerecord/autoSort", methods=['GET'])
def python56316v4v_chargerecord_autosort():
    if request.method == 'GET':#get请求
        msg = {"code": normal_code, "msg": "success",  "data":{"currPage":1,"totalPage":1,"total":1,"pageSize":10,"list":[]}}
        #获取传递的参数
        req_dict = session.get("req_dict")
        req_dict['sort']='clicktime'
        req_dict['order']='desc'

        try:#获取需要排序的content
            __browseClick__= chargerecord.__browseClick__
        except:
            __browseClick__=None
        #根据排序字段进行排序
        if __browseClick__ =='Yes':
            req_dict['sort']='clicknum'
        elif __browseClick__ =='时长':
            req_dict['sort']='browseduration'
        else:
            req_dict['sort']='clicktime'
        #获取排序content
        msg['data']['list'], msg['data']['currPage'], msg['data']['totalPage'], msg['data']['total'], \
        msg['data']['pageSize']  = chargerecord.page(chargerecord, chargerecord, req_dict)

        return jsonify(msg)

#Query a single record
@main_bp.route("/python56316v4v/chargerecord/query", methods=['GET'])
def python56316v4v_chargerecord_query():
    if request.method == 'GET':#get请求
        msg = {"code": normal_code, "msg": "success",  "data":{}}
        #获取传递的参数，根据参数获取单条结果
        req_dict = session.get("req_dict")
        query = db.session.query(chargerecord)
        for key, value in req_dict.items():
            query = query.filter(getattr(chargerecord, key) == value)
        query_result = query.first()
        query_result.__dict__.pop('_sa_instance_state', None)
        msg['data'] = query_result.__dict__
        return jsonify(msg)

# 分页接口（前端）
@main_bp.route("/python56316v4v/chargerecord/list", methods=['GET'])
def python56316v4v_chargerecord_list():
    if request.method == 'GET':#get请求
        msg = {"code": normal_code, "msg": "success",  "data":{"currPage":1,"totalPage":1,"total":1,"pageSize":10,"list":[]}}
        #获取传递的参数
        req_dict = session.get("req_dict")
        if req_dict.__contains__('vipread'):
            del req_dict['vipread']

        userinfo = session.get("params")

        try:#判断YesNo有List权限
            __foreEndListAuth__=chargerecord.__foreEndListAuth__
        except:
            __foreEndListAuth__=None
        #不需要权限判断就去掉userid
        if __foreEndListAuth__ and __foreEndListAuth__!="No":
            tableName=session.get("tableName")
            if tableName!="users" and session.get("params")!=None:
                req_dict['userid']=session.get("params").get("id")

        tableName=session.get("tablename")

        if 'luntan' in 'chargerecord':
            if 'userid' in req_dict.keys():
                del req_dict["userid"]

        if 'discuss' in 'chargerecord':
            if 'userid' in req_dict.keys():
                del req_dict["userid"]
        #根据封装的req_dict字典去筛选获取List数据
        msg['data']['list'], msg['data']['currPage'], msg['data']['totalPage'], msg['data']['total'], \
        msg['data']['pageSize']  = chargerecord.page(chargerecord, chargerecord, req_dict)
        return jsonify(msg)

# 保存接口（后端）
@main_bp.route("/python56316v4v/chargerecord/save", methods=['POST'])
def python56316v4v_chargerecord_save():
    request.operation = "newly increased Recharge Record table"#封装日志content
    if request.method == 'POST':#post请求
        msg = {"code": normal_code, "msg": "success", "data": {}}
        #获取传递的参数
        req_dict = session.get("req_dict")
        for key in req_dict:#将空值转为None
            if req_dict[key] == '':
                req_dict[key] = None

        if chargerecord.__authSeparate__ is not None and chargerecord.__authSeparate__=="Yes" and not req_dict.get("userid"):
            req_dict["userid"] = session.get("params").get("id")
        #保存数据
        error= chargerecord.createbyreq(chargerecord, chargerecord, req_dict)
        if error!=None and error is Exception:
            msg['code'] = crud_error_code
            msg['msg'] = error
        else:
            msg['data'] = error
        return jsonify(msg)

# Add接口（前端）
@main_bp.route("/python56316v4v/chargerecord/add", methods=['POST'])
def python56316v4v_chargerecord_add():
    request.operation = "newly increased Recharge Record table"#封装日志content
    if request.method == 'POST':#post请求
        msg = {"code": normal_code, "msg": "success", "data": {}}
        #获取参数
        req_dict = session.get("req_dict")
        #判断User权限
        try:
            __foreEndListAuth__=chargerecord.__foreEndListAuth__
        except:
            __foreEndListAuth__=None
        #不需要权限则去掉userid
        if __foreEndListAuth__ and __foreEndListAuth__!="No":
            tablename=session.get("tablename")
            if tablename!="users":
                req_dict['userid']=session.get("params").get("id")

        if req_dict.get("userid") is None and chargerecord.__authSeparate__ is not None and chargerecord.__authSeparate__=="Yes":
            req_dict["userid"] = session.get("params").get("id")
        #保存数据
        error= chargerecord.createbyreq(chargerecord, chargerecord, req_dict)
        if error!=None and error is Exception:
            msg['code'] = crud_error_code
            msg['msg'] = error
            return jsonify(msg)
        else:
            msg['data'] = error
        return jsonify(msg)

# 踩、赞接口
@main_bp.route("/python56316v4v/chargerecord/thumbsup/<id_>", methods=['GET'])
def python56316v4v_chargerecord_thumbsup(id_):
    if request.method == 'GET':#get请求
        msg = {"code": normal_code, "msg": "success", "data": {}}
        req_dict = session.get("req_dict")
        id_=int(id_)
        type_=int(req_dict.get("type",0))
        #获取要踩赞的记录
        rets=chargerecord.getbyid(chargerecord, chargerecord,id_)
        update_dict={
            "id":id_,
        }
        #加减数据
        if type_==1:#赞
            update_dict["thumbsupnum"]=int(rets[0].get('thumbsupnum'))+1
        elif type_==2:#踩
            update_dict["crazilynum"]=int(rets[0].get('crazilynum'))+1
        #更新记录
        error = chargerecord.updatebyparams(chargerecord, chargerecord, update_dict)
        if error!=None:
            msg['code'] = crud_error_code
            msg['msg'] = error
        return jsonify(msg)

# Get detailed information (backend)
@main_bp.route("/python56316v4v/chargerecord/info/<id_>", methods=['GET'])
def python56316v4v_chargerecord_info(id_):
    if request.method == 'GET':#get请求
        msg = {"code": normal_code, "msg": "success", "data": {}}
        #根据id获取对应记录
        data = chargerecord.getbyid(chargerecord, chargerecord, int(id_))
        if len(data)>0:
            msg['data']=data[0]
        #Views and clicks
        try:
            __browseClick__= chargerecord.__browseClick__
        except:
            __browseClick__=None

        if __browseClick__  and  "clicknum"  in chargerecord.__table__.columns:
            click_dict={"id":int(id_),"clicknum":str(int(data[0].get("clicknum") or 0)+1)}#增加number of clicks
            ret=chargerecord.updatebyparams(chargerecord,chargerecord,click_dict)#更新记录
            if ret!=None:
                msg['code'] = crud_error_code
                msg['msg'] = ret
        return jsonify(msg)

# Get detailed information (Front-end)
@main_bp.route("/python56316v4v/chargerecord/detail/<id_>", methods=['GET'])
def python56316v4v_chargerecord_detail(id_):
    if request.method == 'GET':#get请求
        msg = {"code": normal_code, "msg": "success", "data": {}}
        #根据id获取对应记录
        data = chargerecord.getbyid(chargerecord, chargerecord, int(id_))
        if len(data)>0:
            msg['data']=data[0]

        #Views and clicks
        try:
            __browseClick__= chargerecord.__browseClick__
        except:
            __browseClick__=None

        if __browseClick__ and "clicknum" in chargerecord.__table__.columns:
            click_dict={"id":int(id_),"clicknum":str(int(data[0].get("clicknum") or 0)+1)}#增加number of clicks
            ret=chargerecord.updatebyparams(chargerecord,chargerecord,click_dict)#更新记录
            if ret!=None:
                msg['code'] = crud_error_code
                msg['msg'] = ret
        return jsonify(msg)

# 更新接口
@main_bp.route("/python56316v4v/chargerecord/update", methods=['POST'])
def python56316v4v_chargerecord_update():
    request.operation = "更新Recharge Record表"#填充日志content
    if request.method == 'POST':#post请求
        msg = {"code": normal_code, "msg": "success", "data": {}}
        req_dict = session.get("req_dict")
        #如果存在Password或number of clicks则不更新
        if req_dict.get("mima") and "mima" not in chargerecord.__table__.columns :
            del req_dict["mima"]
        if req_dict.get("password") and "password" not in chargerecord.__table__.columns :
            del req_dict["password"]
        try:
            del req_dict["clicknum"]
        except:
            pass

        #更新记录
        error = chargerecord.updatebyparams(chargerecord, chargerecord, req_dict)
        if error!=None:
            msg['code'] = crud_error_code
            msg['msg'] = error

        return jsonify(msg)

# Delete接口
@main_bp.route("/python56316v4v/chargerecord/delete", methods=['POST'])
def python56316v4v_chargerecord_delete():
    request.operation = "Delete Recharge Record Table"#更新日志记录
    if request.method == 'POST':#post请求
        msg = {"code": normal_code, "msg": "success", "data": {}}
        req_dict = session.get("req_dict")
        #Delete记录
        error=chargerecord.delete(
            chargerecord,
            req_dict
        )
        if error!=None:
            msg['code'] = crud_error_code
            msg['msg'] = error
        return jsonify(msg)

# 投票接口
@main_bp.route("/python56316v4v/chargerecord/vote/<int:id_>", methods=['POST'])
def python56316v4v_chargerecord_vote(id_):
    if request.method == 'POST':#post请求
        msg = {"code": normal_code, "msg": "success"}
        #根据id获取记录
        data= chargerecord.getbyid(chargerecord, chargerecord, int(id_))
        for i in data:
            #增加投票数并更新记录
            votenum=i.get('votenum')
            if votenum!=None:
                params={"id":int(id_),"votenum":votenum+1}
                error=chargerecord.updatebyparams(chargerecord,chargerecord,params)
                if error!=None:
                    msg['code'] = crud_error_code
                    msg['msg'] = error
        return jsonify(msg)




#获取所有记录List
@main_bp.route("/python56316v4v/chargerecord/lists", methods=['GET'])
def python56316v4v_chargerecord_lists():
    if request.method == 'GET':#get请求
        msg = {"code": normal_code, "msg": "success", "data": []}
        req_dict = session.get("req_dict")
        list,_,_,_,_ = chargerecord.page(chargerecord,chargerecord,req_dict)
        msg['data'] = list
        return jsonify(msg)


