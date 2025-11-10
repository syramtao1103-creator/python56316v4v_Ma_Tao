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
@main_bp.route("/python56316v4v/remaishangpin/register", methods=['POST'])
def python56316v4v_remaishangpin_register():
    if request.method == 'POST':#post请求
        msg = {'code': normal_code, 'message': 'success', 'data': [{}]}
        req_dict = session.get("req_dict")


        #创建新User数据
        error = remaishangpin.createbyreq(remaishangpin, remaishangpin, req_dict)
        if error!=None and error is Exception:
            msg['code'] = crud_error_code
            msg['msg'] = "The user you are trying to register already exists"
        else:
            msg['data'] = error
        #return结果
        return jsonify(msg)

# Login接口
@main_bp.route("/python56316v4v/remaishangpin/login", methods=['GET','POST'])
def python56316v4v_remaishangpin_login():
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
        datas = remaishangpin.getbyparams(remaishangpin, remaishangpin, req_model)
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
        return Auth.authenticate(Auth, remaishangpin, req_dict)



# 登出接口
@main_bp.route("/python56316v4v/remaishangpin/logout", methods=['POST'])
def python56316v4v_remaishangpin_logout():
    if request.method == 'POST':#post请求
        msg = {
            "msg": "Exit successful",
            "code": 0
        }
        req_dict = session.get("req_dict")

        return jsonify(msg)

# resetPassword接口
@main_bp.route("/python56316v4v/remaishangpin/resetPass", methods=['POST'])
def python56316v4v_remaishangpin_resetpass():
    if request.method == 'POST':#post请求
        msg = {"code": normal_code, "msg": "success"}
        #获取传递的参数
        req_dict = session.get("req_dict")

        if req_dict.get('mima') != None:
            req_dict['mima'] = '123456'
        #更新reset后的Password
        error = remaishangpin.updatebyparams(remaishangpin, remaishangpin, req_dict)

        if error != None:
            msg['code'] = crud_error_code
            msg['msg'] = error
        else:
            msg['msg'] = 'The password has been reset to: 123456'
        return jsonify(msg)

# 获取会话信息接口
@main_bp.route("/python56316v4v/remaishangpin/session", methods=['GET'])
def python56316v4v_remaishangpin_session():
    if request.method == 'GET':#get请求
        msg = {"code": normal_code, "data": {}}
        #获取token里的id，查找对应的User数据return
        req_dict={"id":session.get('params').get("id")}
        msg['data']  = remaishangpin.getbyparams(remaishangpin, remaishangpin, req_dict)[0]

        return jsonify(msg)

# Classification Interface (Backend)（后端）
@main_bp.route("/python56316v4v/remaishangpin/page", methods=['GET'])
def python56316v4v_remaishangpin_page():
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
        msg['data']['pageSize']  = remaishangpin.page(remaishangpin, remaishangpin, req_dict, or_clauses)
        return jsonify(msg)


# 排序接口
@main_bp.route("/python56316v4v/remaishangpin/autoSort", methods=['GET'])
def python56316v4v_remaishangpin_autosort():
    if request.method == 'GET':#get请求
        msg = {"code": normal_code, "msg": "success",  "data":{"currPage":1,"totalPage":1,"total":1,"pageSize":10,"list":[]}}
        #获取传递的参数
        req_dict = session.get("req_dict")
        req_dict['sort']='clicktime'
        req_dict['order']='desc'

        try:#获取需要排序的content
            __browseClick__= remaishangpin.__browseClick__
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
        msg['data']['pageSize']  = remaishangpin.page(remaishangpin, remaishangpin, req_dict)

        return jsonify(msg)

#Query a single record
@main_bp.route("/python56316v4v/remaishangpin/query", methods=['GET'])
def python56316v4v_remaishangpin_query():
    if request.method == 'GET':#get请求
        msg = {"code": normal_code, "msg": "success",  "data":{}}
        #获取传递的参数，根据参数获取单条结果
        req_dict = session.get("req_dict")
        query = db.session.query(remaishangpin)
        for key, value in req_dict.items():
            query = query.filter(getattr(remaishangpin, key) == value)
        query_result = query.first()
        query_result.__dict__.pop('_sa_instance_state', None)
        msg['data'] = query_result.__dict__
        return jsonify(msg)

# 分页接口（前端）
@main_bp.route("/python56316v4v/remaishangpin/list", methods=['GET'])
def python56316v4v_remaishangpin_list():
    if request.method == 'GET':#get请求
        msg = {"code": normal_code, "msg": "success",  "data":{"currPage":1,"totalPage":1,"total":1,"pageSize":10,"list":[]}}
        #获取传递的参数
        req_dict = session.get("req_dict")
        if req_dict.__contains__('vipread'):
            del req_dict['vipread']

        userinfo = session.get("params")

        try:#判断YesNo有List权限
            __foreEndListAuth__=remaishangpin.__foreEndListAuth__
        except:
            __foreEndListAuth__=None
        #不需要权限判断就去掉userid
        if __foreEndListAuth__ and __foreEndListAuth__!="No":
            tablename=session.get("tablename")
            if tablename!="users" and session.get("params")!=None:
                req_dict['userid']=session.get("params").get("id")

        tablename=session.get("tablename")

        if 'luntan' in 'remaishangpin':
            if 'userid' in req_dict.keys():
                del req_dict["userid"]

        if 'discuss' in 'remaishangpin':
            if 'userid' in req_dict.keys():
                del req_dict["userid"]
        #根据封装的req_dict字典去筛选获取List数据
        msg['data']['list'], msg['data']['currPage'], msg['data']['totalPage'], msg['data']['total'], \
        msg['data']['pageSize']  = remaishangpin.page(remaishangpin, remaishangpin, req_dict)
        return jsonify(msg)

# 保存接口（后端）
@main_bp.route("/python56316v4v/remaishangpin/save", methods=['POST'])
def python56316v4v_remaishangpin_save():
    request.operation = "newly increasedHot Product"#封装日志content
    if request.method == 'POST':#post请求
        msg = {"code": normal_code, "msg": "success", "data": {}}
        #获取传递的参数
        req_dict = session.get("req_dict")
        for key in req_dict:#将空值转为None
            if req_dict[key] == '':
                req_dict[key] = None

        #保存数据
        error= remaishangpin.createbyreq(remaishangpin, remaishangpin, req_dict)
        if error!=None and error is Exception:
            msg['code'] = crud_error_code
            msg['msg'] = error
        else:
            msg['data'] = error
        return jsonify(msg)

# Add接口（前端）
@main_bp.route("/python56316v4v/remaishangpin/add", methods=['POST'])
def python56316v4v_remaishangpin_add():
    request.operation = "newly increasedHot Product"#封装日志content
    if request.method == 'POST':#post请求
        msg = {"code": normal_code, "msg": "success", "data": {}}
        #获取参数
        req_dict = session.get("req_dict")
        #判断User权限
        try:
            __foreEndListAuth__=remaishangpin.__foreEndListAuth__
        except:
            __foreEndListAuth__=None
        #不需要权限则去掉userid
        if __foreEndListAuth__ and __foreEndListAuth__!="No":
            tablename=session.get("tablename")
            if tablename!="users":
                req_dict['userid']=session.get("params").get("id")

        #保存数据
        error= remaishangpin.createbyreq(remaishangpin, remaishangpin, req_dict)
        if error!=None and error is Exception:
            msg['code'] = crud_error_code
            msg['msg'] = error
            return jsonify(msg)
        else:
            msg['data'] = error
        return jsonify(msg)

# 踩、赞接口
@main_bp.route("/python56316v4v/remaishangpin/thumbsup/<id_>", methods=['GET'])
def python56316v4v_remaishangpin_thumbsup(id_):
    if request.method == 'GET':#get请求
        msg = {"code": normal_code, "msg": "success", "data": {}}
        req_dict = session.get("req_dict")
        id_=int(id_)
        type_=int(req_dict.get("type",0))
        #获取要踩赞的记录
        rets=remaishangpin.getbyid(remaishangpin, remaishangpin,id_)
        update_dict={
            "id":id_,
        }
        #加减数据
        if type_==1:#赞
            update_dict["thumbsupnum"]=int(rets[0].get('thumbsupnum'))+1
        elif type_==2:#踩
            update_dict["crazilynum"]=int(rets[0].get('crazilynum'))+1
        #更新记录
        error = remaishangpin.updatebyparams(remaishangpin, remaishangpin, update_dict)
        if error!=None:
            msg['code'] = crud_error_code
            msg['msg'] = error
        return jsonify(msg)

# Get detailed information (backend)
@main_bp.route("/python56316v4v/remaishangpin/info/<id_>", methods=['GET'])
def python56316v4v_remaishangpin_info(id_):
    if request.method == 'GET':#get请求
        msg = {"code": normal_code, "msg": "success", "data": {}}
        #根据id获取对应记录
        data = remaishangpin.getbyid(remaishangpin, remaishangpin, int(id_))
        if len(data)>0:
            msg['data']=data[0]
        #Views and clicks
        try:
            __browseClick__= remaishangpin.__browseClick__
        except:
            __browseClick__=None

        if __browseClick__  and  "clicknum"  in remaishangpin.__table__.columns:
            click_dict={"id":int(id_),"clicknum":str(int(data[0].get("clicknum") or 0)+1)}#增加number of clicks
            ret=remaishangpin.updatebyparams(remaishangpin,remaishangpin,click_dict)#更新记录
            if ret!=None:
                msg['code'] = crud_error_code
                msg['msg'] = ret
        return jsonify(msg)

# Get detailed information (Front-end)
@main_bp.route("/python56316v4v/remaishangpin/detail/<id_>", methods=['GET'])
def python56316v4v_remaishangpin_detail(id_):
    if request.method == 'GET':#get请求
        msg = {"code": normal_code, "msg": "success", "data": {}}
        #根据id获取对应记录
        data = remaishangpin.getbyid(remaishangpin, remaishangpin, int(id_))
        if len(data)>0:
            msg['data']=data[0]

        #Views and clicks
        try:
            __browseClick__= remaishangpin.__browseClick__
        except:
            __browseClick__=None

        if __browseClick__ and "clicknum" in remaishangpin.__table__.columns:
            click_dict={"id":int(id_),"clicknum":str(int(data[0].get("clicknum") or 0)+1)}#增加number of clicks
            ret=remaishangpin.updatebyparams(remaishangpin,remaishangpin,click_dict)#更新记录
            if ret!=None:
                msg['code'] = crud_error_code
                msg['msg'] = ret
        return jsonify(msg)

# 更新接口
@main_bp.route("/python56316v4v/remaishangpin/update", methods=['POST'])
def python56316v4v_remaishangpin_update():
    request.operation = "更新Hot Product"#填充日志content
    if request.method == 'POST':#post请求
        msg = {"code": normal_code, "msg": "success", "data": {}}
        req_dict = session.get("req_dict")
        #如果存在Password或number of clicks则不更新
        if req_dict.get("mima") and "mima" not in remaishangpin.__table__.columns :
            del req_dict["mima"]
        if req_dict.get("password") and "password" not in remaishangpin.__table__.columns :
            del req_dict["password"]
        try:
            del req_dict["clicknum"]
        except:
            pass

        #更新记录
        error = remaishangpin.updatebyparams(remaishangpin, remaishangpin, req_dict)
        if error!=None:
            msg['code'] = crud_error_code
            msg['msg'] = error

        return jsonify(msg)

# Delete接口
@main_bp.route("/python56316v4v/remaishangpin/delete", methods=['POST'])
def python56316v4v_remaishangpin_delete():
    request.operation = "DeleteHot Product"#更新日志记录
    if request.method == 'POST':#post请求
        msg = {"code": normal_code, "msg": "success", "data": {}}
        req_dict = session.get("req_dict")
        #Delete记录
        error=remaishangpin.delete(
            remaishangpin,
            req_dict
        )
        if error!=None:
            msg['code'] = crud_error_code
            msg['msg'] = error
        return jsonify(msg)

# 投票接口
@main_bp.route("/python56316v4v/remaishangpin/vote/<int:id_>", methods=['POST'])
def python56316v4v_remaishangpin_vote(id_):
    if request.method == 'POST':#post请求
        msg = {"code": normal_code, "msg": "success"}
        #根据id获取记录
        data= remaishangpin.getbyid(remaishangpin, remaishangpin, int(id_))
        for i in data:
            #增加投票数并更新记录
            votenum=i.get('votenum')
            if votenum!=None:
                params={"id":int(id_),"votenum":votenum+1}
                error=remaishangpin.updatebyparams(remaishangpin,remaishangpin,params)
                if error!=None:
                    msg['code'] = crud_error_code
                    msg['msg'] = error
        return jsonify(msg)

import math
#计算相似度
def cosine_similarity(a, b):
    numerator = sum([a[key] * b[key] for key in a if key in b])
    denominator = math.sqrt(sum([a[key]**2 for key in a])) * math.sqrt(sum([b[key]**2 for key in b]))
    return numerator / denominator

#协同算法
@main_bp.route("/python56316v4v/remaishangpin/autoSort2", methods=['GET'])
def python56316v4v_remaishangpin_autoSort2():
    if request.method == 'GET':#get请求
        user_ratings = {}
        req_dict = session.get("req_dict")
        userinfo = session.get("params")
        #Query all order contents
        sql = "select * from orders order by addtime desc"
        data = db.session.execute(sql)
        data_dict = [dict(zip(result.keys(), result)) for result in data.fetchall()]
        #封装userid、goodid的矩阵
        for item in data_dict:
            if user_ratings.__contains__(item["userid"]):
                ratings_dict = user_ratings[item["userid"]]
                if ratings_dict.__contains__(item["goodid"]):
                    ratings_dict[str(item["goodid"])]+=1
                else:
                    ratings_dict[str(item["goodid"])] =1
            else:
                user_ratings[item["userid"]] = {
                    str(item["goodid"]):1
                }
        sorted_recommended_goods=[]
        try:
            # 计算目标User与其他User的相似度
            similarities = {other_user: cosine_similarity(user_ratings[userinfo.get("id")], user_ratings[other_user])
                            for other_user in user_ratings if other_user != userinfo.get("id")}
            # 找到与目标User最相似的User
            most_similar_user = sorted(similarities, key=similarities.get, reverse=True)[0]
            # Find the most similar products that the target user has not purchased before
            recommended_goods = {goods: rating for goods, rating in user_ratings[most_similar_user].items() if
                                 goods not in user_ratings[userinfo.get("id")]}
            # 按Score降序排列Recommend
            sorted_recommended_goods = sorted(recommended_goods, key=recommended_goods.get, reverse=True)
        except:
            pass

        L = []
        #Query the list to be recommended in the order of Score (prioritize the same type that the current User has not purchased)
        where = " AND ".join([f"{key} = '{value}'" for key, value in req_dict.items() if key!="page" and key!="limit" and key!="order"and key!="sort"])
        if where:
            sql = f'''SELECT * FROM (SELECT * FROM remaishangpin WHERE {where}) AS table1 WHERE id IN ('{"','".join(sorted_recommended_goods)}') union all SELECT * FROM (SELECT * FROM remaishangpin WHERE {where}) AS table1 WHERE id NOT IN ('{"','".join(sorted_recommended_goods)}')'''
        else:
            sql ="select * from remaishangpin where id in ('%s"%("','").join(sorted_recommended_goods)+"') union all select * from remaishangpin where id not in('%s"%("','").join(sorted_recommended_goods)+"')"
        #execution query
        data = db.session.execute(sql)
        #封装结果
        data_dict = [dict(zip(result.keys(), result)) for result in data.fetchall()]
        for online_dict in data_dict:
            for key in online_dict:
                if 'datetime.datetime' in str(type(online_dict[key])):
                    online_dict[key] = online_dict[key].strftime(
                        "%Y-%m-%d %H:%M:%S")
                elif 'datetime' in str(type(online_dict[key])):
                    online_dict[key] = online_dict[key].strftime(
                        "%Y-%m-%d %H:%M:%S")
                else:
                    pass
            L.append(online_dict)
        #return封装的json结果
        return jsonify({"code": 0, "msg": '',  "data":{"currPage":1,"totalPage":1,"total":1,"pageSize":5,"list": L[0:int(req_dict['limit'])]}})



#提醒接口
@main_bp.route("/python56316v4v/remaishangpin/remind/<columnName>/<type>", methods=['GET'])  #
def python56316v4v_remaishangpin_remind(columnName,type):
    if request.method == 'GET':#get请求
        msg = {"code": normal_code, 'count': 0}
        # Combined query parameters
        params = session.get("req_dict")

        remindstart = 0
        remindend =9999990
        if int(type)==1:#设置提醒的开始数字和结束数据
            if params.get('remindstart') == None and params.get('remindend') != None:
                params['remindstart'] = 0
                params['remindend'] = int(params['remindend'])
            elif params.get('remindstart') != None and params.get('remindend') == None:
                params['remindstart'] = int(params['remindstart'])
                params['remindend'] = 999999
            elif params.get('remindstart') == None and params.get('remindend') == None:
                params['remindstart'] = 0
                params['remindend'] = 999999
            else:
                params['remindstart'] = int(params.get('remindstart'))
                params['remindend'] =  int(params.get('remindend'))
        elif int(type)==2:#设置提醒的开始日期和结束日期
            current_time=int(time.time())
            if params.get('remindstart') == None and params.get('remindend') != None:
                starttime=current_time-60*60*24*365*2
                params['remindstart'] = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(starttime))
                endtime=current_time+60*60*24*params.get('remindend')
                params['remindend'] = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(endtime))

            elif params.get('remindstart') != None and params.get('remindend') == None:
                starttime= current_time - 60 * 60 * 24 * params.get('remindstart')
                params['remindstart']=time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(starttime))
                endtime=current_time+60*60*24*365*2
                params['remindend'] = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(endtime))
            elif params.get('remindstart') == None and params.get('remindend') == None:
                starttime = current_time - 60 * 60 * 24 * 365 * 2
                params['remindstart'] = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(starttime))
                endtime = current_time + 60 * 60 * 24 * 365 * 2
                params['remindend'] = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(endtime))
        elif int(type)==3:
            remindstart_str = params.get('remindstart')
            del params["remindstart"]
            # 2. 按逗号切割并清理结果
            levels = [level.strip() for level in remindstart_str.split(",") if level.strip()]
            conditions = []
            column = getattr(remaishangpin, columnName)
            for level in levels:
                conditions.append(column.contains(level))
            records = remaishangpin.query.filter(or_(*conditions)).filter_by(**params).all()
            # 5. return结果
            result = [record.to_dict() for record in records]
            msg['count'] = len(result)
            msg['data'] = [i["shangpinmingcheng"] for i in result]
            # returnjson结果
            return jsonify(msg)

        #获取需要提醒的记录
        data = remaishangpin.getbetweenparams(
            remaishangpin,
            remaishangpin,
            columnName,
            params
        )

        msg['count'] = len(data)
        msg['data'] = [i["shangpinmingcheng"] for i in data]
        #returnjson结果
        return jsonify(msg)


#获取所有记录List
@main_bp.route("/python56316v4v/remaishangpin/lists", methods=['GET'])
def python56316v4v_remaishangpin_lists():
    if request.method == 'GET':#get请求
        msg = {"code": normal_code, "msg": "success", "data": []}
        req_dict = session.get("req_dict")
        list,_,_,_,_ = remaishangpin.page(remaishangpin,remaishangpin,req_dict)
        msg['data'] = list
        return jsonify(msg)


