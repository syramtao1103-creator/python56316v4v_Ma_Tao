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
@main_bp.route("/python56316v4v/yonghu/register", methods=['POST'])
def python56316v4v_yonghu_register():
    if request.method == 'POST':#post请求
        msg = {'code': normal_code, 'message': 'success', 'data': [{}]}
        req_dict = session.get("req_dict")

        #判断唯一化的字段YesNo已经存在相同content，已存在则不让保存
        if yonghu.count(yonghu, yonghu, {"yonghuzhanghao":req_dict["yonghuzhanghao"]})>0:
            msg['code'] = crud_error_code
            msg['msg'] = "The UserAccount already exists"
            return jsonify(msg)

        #创建新User数据
        error = yonghu.createbyreq(yonghu, yonghu, req_dict)
        if error!=None and error is Exception:
            msg['code'] = crud_error_code
            msg['msg'] = "The user you are trying to register already exists"
        else:
            msg['data'] = error
        #return结果
        return jsonify(msg)

# Login接口
@main_bp.route("/python56316v4v/yonghu/login", methods=['GET','POST'])
def python56316v4v_yonghu_login():
    if request.method == 'GET' or request.method == 'POST':#get、post请求
        msg = {"code": normal_code, "msg": "success", "data": {}}
        #Obtain the User Name and Password parameters
        req_dict = session.get("req_dict")
        req_model = session.get("req_dict")
        try:
            del req_model['role']
        except:
            pass
        #判断AccountYesNo已经锁定
        username = req_dict.get('username')
        params = {yonghu.__loginUser__:username}
        userList = yonghu.getbyparams(yonghu, yonghu, params)
        if userList and userList[0].get('status')==1:
            msg['code']=other_code
            msg['msg'] = "Your account has been locked. Please contact the administrator for review!"
            return jsonify(msg)
        #根据User Name获取User数据
        datas = yonghu.getbyparams(yonghu, yonghu, req_model)
        if not datas:#如果为空则代表AccountThe password is incorrect or the user does not exist
            if userList:
                #有该Account,YesPassword错误，newly increased一次Number of incorrect password attempts
                userList[0]['passwordwrongnum'] += 1
                if userList[0].get('passwordwrongnum')>= 3:
                    userList[0]['status'] = 1
                yonghu.updatebyparams(yonghu,yonghu,userList[0])
            msg['code'] = password_error_code
            msg['msg']='The password is incorrect or the user does not exist'
            return jsonify(msg)


        req_dict['id'] = datas[0].get('id')
        try:
            del req_dict['mima']
        except:
            pass
        #新建User缓存数据并return结果
        return Auth.authenticate(Auth, yonghu, req_dict)



# 登出接口
@main_bp.route("/python56316v4v/yonghu/logout", methods=['POST'])
def python56316v4v_yonghu_logout():
    if request.method == 'POST':#post请求
        msg = {
            "msg": "Exit successful",
            "code": 0
        }
        req_dict = session.get("req_dict")

        return jsonify(msg)

# resetPassword接口
@main_bp.route("/python56316v4v/yonghu/resetPass", methods=['POST'])
def python56316v4v_yonghu_resetpass():
    if request.method == 'POST':#post请求
        msg = {"code": normal_code, "msg": "success"}
        #获取传递的参数
        req_dict = session.get("req_dict")

        if req_dict.get('mima') != None:
            req_dict['mima'] = '123456'
        #更新reset后的Password
        error = yonghu.updatebyparams(yonghu, yonghu, req_dict)

        if error != None:
            msg['code'] = crud_error_code
            msg['msg'] = error
        else:
            msg['msg'] = 'The password has been reset to: 123456'
        return jsonify(msg)

# 获取会话信息接口
@main_bp.route("/python56316v4v/yonghu/session", methods=['GET'])
def python56316v4v_yonghu_session():
    if request.method == 'GET':#get请求
        msg = {"code": normal_code, "data": {}}
        #获取token里的id，查找对应的User数据return
        req_dict={"id":session.get('params').get("id")}
        msg['data']  = yonghu.getbyparams(yonghu, yonghu, req_dict)[0]

        return jsonify(msg)

# Classification Interface (Backend)（后端）
@main_bp.route("/python56316v4v/yonghu/page", methods=['GET'])
def python56316v4v_yonghu_page():
    if request.method == 'GET':#get请求
        msg = {"code": normal_code, "msg": "success",  "data":{"currPage":1,"totalPage":1,"total":1,"pageSize":10,"list":[]}}
        #获取传递的参数
        req_dict = session.get("req_dict")
        userinfo = session.get("params")
        tablename=session.get("tablename")

        clause_args = []
        or_clauses = or_(*clause_args)
        #Query list data
        msg['data']['list'], msg['data']['currPage'], msg['data']['totalPage'], msg['data']['total'], \
        msg['data']['pageSize']  = yonghu.page(yonghu, yonghu, req_dict, or_clauses)
        return jsonify(msg)


# 排序接口
@main_bp.route("/python56316v4v/yonghu/autoSort", methods=['GET'])
def python56316v4v_yonghu_autosort():
    if request.method == 'GET':#get请求
        msg = {"code": normal_code, "msg": "success",  "data":{"currPage":1,"totalPage":1,"total":1,"pageSize":10,"list":[]}}
        #获取传递的参数
        req_dict = session.get("req_dict")
        req_dict['sort']='clicktime'
        req_dict['order']='desc'

        try:#获取需要排序的content
            __browseClick__= yonghu.__browseClick__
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
        msg['data']['pageSize']  = yonghu.page(yonghu, yonghu, req_dict)

        return jsonify(msg)

#Query a single record
@main_bp.route("/python56316v4v/yonghu/query", methods=['GET'])
def python56316v4v_yonghu_query():
    if request.method == 'GET':#get请求
        msg = {"code": normal_code, "msg": "success",  "data":{}}
        #获取传递的参数，根据参数获取单条结果
        req_dict = session.get("req_dict")
        query = db.session.query(yonghu)
        for key, value in req_dict.items():
            query = query.filter(getattr(yonghu, key) == value)
        query_result = query.first()
        query_result.__dict__.pop('_sa_instance_state', None)
        msg['data'] = query_result.__dict__
        return jsonify(msg)

# 分页接口（前端）
@main_bp.route("/python56316v4v/yonghu/list", methods=['GET'])
def python56316v4v_yonghu_list():
    if request.method == 'GET':#get请求
        msg = {"code": normal_code, "msg": "success",  "data":{"currPage":1,"totalPage":1,"total":1,"pageSize":10,"list":[]}}
        #获取传递的参数
        req_dict = session.get("req_dict")
        if req_dict.__contains__('vipread'):
            del req_dict['vipread']

        userinfo = session.get("params")

        try:#判断YesNo有List权限
            __foreEndListAuth__=yonghu.__foreEndListAuth__
        except:
            __foreEndListAuth__=None
        #不需要权限判断就去掉userid
        if __foreEndListAuth__ and __foreEndListAuth__!="No":
            tablename=session.get("tablename")
            if tablename!="users" and session.get("params")!=None:
                req_dict['userid']=session.get("params").get("id")

        tablename=session.get("tablename")

        if 'luntan' in 'yonghu':
            if 'userid' in req_dict.keys():
                del req_dict["userid"]

        if 'discuss' in 'yonghu':
            if 'userid' in req_dict.keys():
                del req_dict["userid"]
        #根据封装的req_dict字典去筛选获取List数据
        msg['data']['list'], msg['data']['currPage'], msg['data']['totalPage'], msg['data']['total'], \
        msg['data']['pageSize']  = yonghu.page(yonghu, yonghu, req_dict)
        return jsonify(msg)

# 保存接口（后端）
@main_bp.route("/python56316v4v/yonghu/save", methods=['POST'])
def python56316v4v_yonghu_save():
    request.operation = "newly increasedUser"#封装日志content
    if request.method == 'POST':#post请求
        msg = {"code": normal_code, "msg": "success", "data": {}}
        #获取传递的参数
        req_dict = session.get("req_dict")
        #判断唯一化的字段YesNo已经存在相同content，已存在则不让保存
        if yonghu.count(yonghu, yonghu, {"yonghuzhanghao":req_dict["yonghuzhanghao"]})>0:
            msg['code'] = crud_error_code
            msg['msg'] = "The UserAccount already exists"
            return jsonify(msg)
        for key in req_dict:#将空值转为None
            if req_dict[key] == '':
                req_dict[key] = None

        #保存数据
        error= yonghu.createbyreq(yonghu, yonghu, req_dict)
        if error!=None and error is Exception:
            msg['code'] = crud_error_code
            msg['msg'] = error
        else:
            msg['data'] = error
        return jsonify(msg)

# Add接口（前端）
@main_bp.route("/python56316v4v/yonghu/add", methods=['POST'])
def python56316v4v_yonghu_add():
    request.operation = "newly increasedUser"#封装日志content
    if request.method == 'POST':#post请求
        msg = {"code": normal_code, "msg": "success", "data": {}}
        #获取参数
        req_dict = session.get("req_dict")
        #判断唯一化的字段YesNo已经存在相同content，已存在则不让保存
        if yonghu.count(yonghu, yonghu, {"yonghuzhanghao":req_dict["yonghuzhanghao"]})>0:
            msg['code'] = crud_error_code
            msg['msg'] = "The UserAccount already exists"
            return jsonify(msg)
        #判断User权限
        try:
            __foreEndListAuth__=yonghu.__foreEndListAuth__
        except:
            __foreEndListAuth__=None
        #不需要权限则去掉userid
        if __foreEndListAuth__ and __foreEndListAuth__!="No":
            tablename=session.get("tablename")
            if tablename!="users":
                req_dict['userid']=session.get("params").get("id")

        #保存数据
        error= yonghu.createbyreq(yonghu, yonghu, req_dict)
        if error!=None and error is Exception:
            msg['code'] = crud_error_code
            msg['msg'] = error
            return jsonify(msg)
        else:
            msg['data'] = error
        return jsonify(msg)

# 踩、赞接口
@main_bp.route("/python56316v4v/yonghu/thumbsup/<id_>", methods=['GET'])
def python56316v4v_yonghu_thumbsup(id_):
    if request.method == 'GET':#get请求
        msg = {"code": normal_code, "msg": "success", "data": {}}
        req_dict = session.get("req_dict")
        id_=int(id_)
        type_=int(req_dict.get("type",0))
        #获取要踩赞的记录
        rets=yonghu.getbyid(yonghu, yonghu,id_)
        update_dict={
            "id":id_,
        }
        #加减数据
        if type_==1:#赞
            update_dict["thumbsupnum"]=int(rets[0].get('thumbsupnum'))+1
        elif type_==2:#踩
            update_dict["crazilynum"]=int(rets[0].get('crazilynum'))+1
        #更新记录
        error = yonghu.updatebyparams(yonghu, yonghu, update_dict)
        if error!=None:
            msg['code'] = crud_error_code
            msg['msg'] = error
        return jsonify(msg)

# Get detailed information (backend)
@main_bp.route("/python56316v4v/yonghu/info/<id_>", methods=['GET'])
def python56316v4v_yonghu_info(id_):
    if request.method == 'GET':#get请求
        msg = {"code": normal_code, "msg": "success", "data": {}}
        #根据id获取对应记录
        data = yonghu.getbyid(yonghu, yonghu, int(id_))
        if len(data)>0:
            msg['data']=data[0]
        #Views and clicks
        try:
            __browseClick__= yonghu.__browseClick__
        except:
            __browseClick__=None

        if __browseClick__  and  "clicknum"  in yonghu.__table__.columns:
            click_dict={"id":int(id_),"clicknum":str(int(data[0].get("clicknum") or 0)+1)}#增加number of clicks
            ret=yonghu.updatebyparams(yonghu,yonghu,click_dict)#更新记录
            if ret!=None:
                msg['code'] = crud_error_code
                msg['msg'] = ret
        return jsonify(msg)

# Get detailed information (Front-end)
@main_bp.route("/python56316v4v/yonghu/detail/<id_>", methods=['GET'])
def python56316v4v_yonghu_detail(id_):
    if request.method == 'GET':#get请求
        msg = {"code": normal_code, "msg": "success", "data": {}}
        #根据id获取对应记录
        data = yonghu.getbyid(yonghu, yonghu, int(id_))
        if len(data)>0:
            msg['data']=data[0]

        #Views and clicks
        try:
            __browseClick__= yonghu.__browseClick__
        except:
            __browseClick__=None

        if __browseClick__ and "clicknum" in yonghu.__table__.columns:
            click_dict={"id":int(id_),"clicknum":str(int(data[0].get("clicknum") or 0)+1)}#增加number of clicks
            ret=yonghu.updatebyparams(yonghu,yonghu,click_dict)#更新记录
            if ret!=None:
                msg['code'] = crud_error_code
                msg['msg'] = ret
        return jsonify(msg)

# 更新接口
@main_bp.route("/python56316v4v/yonghu/update", methods=['POST'])
def python56316v4v_yonghu_update():
    request.operation = "Update User"#填充日志content
    if request.method == 'POST':#post请求
        msg = {"code": normal_code, "msg": "success", "data": {}}
        req_dict = session.get("req_dict")

        if db.session.query(func.count(getattr(yonghu, 'id'))).filter(yonghu.id !=req_dict["id"], yonghu.yonghuzhanghao == req_dict["yonghuzhanghao"]).scalar()>0:
            msg['code'] = crud_error_code
            msg['msg'] = "The UserAccount already exists"
            return jsonify(msg)
        #如果存在Password或number of clicks则不更新
        if req_dict.get("mima") and "mima" not in yonghu.__table__.columns :
            del req_dict["mima"]
        if req_dict.get("password") and "password" not in yonghu.__table__.columns :
            del req_dict["password"]
        try:
            del req_dict["clicknum"]
        except:
            pass

        #更新记录
        error = yonghu.updatebyparams(yonghu, yonghu, req_dict)
        if error!=None:
            msg['code'] = crud_error_code
            msg['msg'] = error

        return jsonify(msg)

# Delete接口
@main_bp.route("/python56316v4v/yonghu/delete", methods=['POST'])
def python56316v4v_yonghu_delete():
    request.operation = "DeleteUser"#更新日志记录
    if request.method == 'POST':#post请求
        msg = {"code": normal_code, "msg": "success", "data": {}}
        req_dict = session.get("req_dict")
        #Delete记录
        error=yonghu.delete(
            yonghu,
            req_dict
        )
        if error!=None:
            msg['code'] = crud_error_code
            msg['msg'] = error
        return jsonify(msg)

# 投票接口
@main_bp.route("/python56316v4v/yonghu/vote/<int:id_>", methods=['POST'])
def python56316v4v_yonghu_vote(id_):
    if request.method == 'POST':#post请求
        msg = {"code": normal_code, "msg": "success"}
        #根据id获取记录
        data= yonghu.getbyid(yonghu, yonghu, int(id_))
        for i in data:
            #增加投票数并更新记录
            votenum=i.get('votenum')
            if votenum!=None:
                params={"id":int(id_),"votenum":votenum+1}
                error=yonghu.updatebyparams(yonghu,yonghu,params)
                if error!=None:
                    msg['code'] = crud_error_code
                    msg['msg'] = error
        return jsonify(msg)




#获取所有记录List
@main_bp.route("/python56316v4v/yonghu/lists", methods=['GET'])
def python56316v4v_yonghu_lists():
    if request.method == 'GET':#get请求
        msg = {"code": normal_code, "msg": "success", "data": []}
        req_dict = session.get("req_dict")
        list,_,_,_,_ = yonghu.page(yonghu,yonghu,req_dict)
        msg['data'] = list
        return jsonify(msg)


