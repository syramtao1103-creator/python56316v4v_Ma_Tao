# coding:utf-8
import random
from datetime import datetime
from sqlalchemy import text,TIMESTAMP

from api.models.models import Base_model
from api.exts import db
from sqlalchemy.dialects.mysql import DOUBLE,LONGTEXT
# Personal Information
class yonghu(Base_model):
    __doc__ = u'''yonghu'''
    __tablename__ = 'yonghu'

    __loginUser__='yonghuzhanghao'


    __authTables__={}
    __authPeople__='Yes'
    __authSeparate__='No'
    __thumbsUp__='No'
    __intelRecom__='No'
    __browseClick__='No'
    __foreEndListAuth__='No'
    __foreEndList__='Yes'
    __isAdmin__='No'
    id = db.Column(db.BigInteger, primary_key=True,autoincrement=False,comment='主键')
    addtime = db.Column(TIMESTAMP, server_default=text('CURRENT_TIMESTAMP'), server_onupdate=text('CURRENT_TIMESTAMP'))
    yonghuzhanghao=db.Column( db.VARCHAR(255),  nullable=True,unique=True,comment='UserAccount' )
    mima=db.Column( db.VARCHAR(255), nullable=False, unique=False,comment='Password' )
    yonghuxingming=db.Column( db.VARCHAR(255),  nullable=True, unique=False,comment='User Name' )
    touxiang=db.Column( db.Text,  nullable=True, unique=False,comment='Profile Photo' )
    xingbie=db.Column( db.VARCHAR(255),  nullable=True, unique=False,comment='Gender' )
    lianxifangshi=db.Column( db.VARCHAR(255),  nullable=True, unique=False,comment='Contact Information' )
    money=db.Column( db.Float,default=0 ,  nullable=True, unique=False,comment='balance' )
    status=db.Column( db.Integer,default=0 ,  nullable=True, unique=False,comment='status' )
    passwordwrongnum=db.Column( db.Integer,default=0 ,  nullable=True, unique=False,comment='Number of incorrect password attempts' )

class shangpinfenlei(Base_model):
    __doc__ = u'''shangpinfenlei'''
    __tablename__ = 'shangpinfenlei'



    __authTables__={}
    __authPeople__='No'
    __authSeparate__='No'
    __thumbsUp__='No'
    __intelRecom__='No'
    __browseClick__='No'
    __foreEndListAuth__='No'
    __foreEndList__='Yes'
    __isAdmin__='No'
    id = db.Column(db.BigInteger, primary_key=True,autoincrement=False,comment='主键')
    addtime = db.Column(TIMESTAMP, server_default=text('CURRENT_TIMESTAMP'), server_onupdate=text('CURRENT_TIMESTAMP'))
    shangpinfenlei=db.Column( db.VARCHAR(255),  nullable=True, unique=False,comment='Goods Category' )
    image=db.Column( db.Text,  nullable=True, unique=False,comment='picture' )

class remaishangpin(Base_model):
    __doc__ = u'''remaishangpin'''
    __tablename__ = 'remaishangpin'



    __authTables__={}
    __authPeople__='No'
    __authSeparate__='No'
    __thumbsUp__='Yes'
    __intelRecom__='用协'
    __browseClick__='Yes'
    __foreEndListAuth__='No'
    __foreEndList__='Yes'
    __isAdmin__='No'
    id = db.Column(db.BigInteger, primary_key=True,autoincrement=False,comment='主键')
    addtime = db.Column(TIMESTAMP, server_default=text('CURRENT_TIMESTAMP'), server_onupdate=text('CURRENT_TIMESTAMP'))
    shangpinbianhao=db.Column( db.VARCHAR(255),  nullable=True,unique=True,comment='Product ID' )
    shangpinmingcheng=db.Column( db.VARCHAR(255),  nullable=True, unique=False,comment='Product Name' )
    shangpintupian=db.Column( db.Text,  nullable=True, unique=False,comment='Product image' )
    shangpinfenlei=db.Column( db.VARCHAR(255),  nullable=True, unique=False,comment='Goods Category' )
    pinpai=db.Column( db.VARCHAR(255),  nullable=True, unique=False,comment='Brand' )
    guige=db.Column( db.VARCHAR(255),  nullable=True, unique=False,comment='Specification' )
    shangpinxiangqing=db.Column( db.Text,  nullable=True, unique=False,comment='product details' )
    onelimittimes=db.Column( db.Integer,default=-1 ,  nullable=True, unique=False,comment='Single limit' )
    alllimittimes=db.Column( db.Integer,default=-1 ,  nullable=True, unique=False,comment='inventory' )
    price=db.Column( db.Float,default=0 , nullable=False, unique=False,comment='Price' )
    thumbsupnum=db.Column( db.Integer,default=0 ,  nullable=True, unique=False,comment='赞' )
    crazilynum=db.Column( db.Integer,default=0 ,  nullable=True, unique=False,comment='踩' )
    clicktime=db.Column( db.DateTime,  nullable=True, unique=False,comment='最近点击时间' )
    clicknum=db.Column( db.Integer,default=0 ,  nullable=True, unique=False,comment='number of clicks' )
    discussnum=db.Column( db.Integer,default=0 ,  nullable=True, unique=False,comment='number of comments' )
    totalscore=db.Column( db.Float,default=0 ,  nullable=True, unique=False,comment='Score' )
    onshelves=db.Column( db.Integer,default=1 ,  nullable=True, unique=False,comment='Whether to list or not(1:上架，0:下架)' )
    storeupnum=db.Column( db.Integer,default=0 ,  nullable=True, unique=False,comment='Number of collections' )

class rukuxinxi(Base_model):
    __doc__ = u'''rukuxinxi'''
    __tablename__ = 'rukuxinxi'



    __authTables__={}
    __authPeople__='No'
    __authSeparate__='No'
    __thumbsUp__='No'
    __intelRecom__='No'
    __browseClick__='No'
    __foreEndListAuth__='No'
    __foreEndList__='Yes'
    __isAdmin__='No'
    id = db.Column(db.BigInteger, primary_key=True,autoincrement=False,comment='主键')
    addtime = db.Column(TIMESTAMP, server_default=text('CURRENT_TIMESTAMP'), server_onupdate=text('CURRENT_TIMESTAMP'))
    rukudanhao=db.Column( db.VARCHAR(255),  nullable=True,unique=True,comment='Warehouse Entry Number' )
    shangpinmingcheng=db.Column( db.VARCHAR(255),  nullable=True, unique=False,comment='Product Name' )
    shangpintupian=db.Column( db.Text,  nullable=True, unique=False,comment='Product image' )
    shangpinfenlei=db.Column( db.VARCHAR(255),  nullable=True, unique=False,comment='Goods Category' )
    alllimittimes=db.Column( db.Integer, default=0 ,  nullable=True, unique=False,comment='Quantity in stock' )
    gongyingshangmingcheng=db.Column( db.VARCHAR(255),  nullable=True, unique=False,comment='Supplier Name' )
    rukubeizhu=db.Column( db.VARCHAR(255),  nullable=True, unique=False,comment='Remarks on Warehouse Entry' )
    rukushijian=db.Column( db.DateTime,  nullable=True, unique=False,comment='Warehouse Entry Time' )

class orders(Base_model):
    __doc__ = u'''orders'''
    __tablename__ = 'orders'



    __authTables__={}
    __authPeople__='No'
    __authSeparate__='Yes'
    __thumbsUp__='No'
    __intelRecom__='No'
    __browseClick__='No'
    __foreEndListAuth__='No'
    __foreEndList__='No'
    __isAdmin__='No'
    id = db.Column(db.BigInteger, primary_key=True,autoincrement=False,comment='主键')
    addtime = db.Column(TIMESTAMP, server_default=text('CURRENT_TIMESTAMP'), server_onupdate=text('CURRENT_TIMESTAMP'))
    orderid=db.Column( db.VARCHAR(255), nullable=False,unique=True,comment='order reference' )
    goodid=db.Column( db.BigInteger, default=0 , nullable=False, unique=False,comment='Product ID' )
    goodname=db.Column( db.VARCHAR(255),  nullable=True, unique=False,comment='Product Name' )
    goodtype=db.Column( db.VARCHAR(255),  nullable=True, unique=False,comment='type of merchandise' )
    picture=db.Column( db.Text, nullable=False, unique=False,comment='picture' )
    buynumber=db.Column( db.Integer, default=0 ,  nullable=True, unique=False,comment='purchase quantity' )
    price=db.Column( db.Float, default=0 ,  nullable=True, unique=False,comment='unit price' )
    total=db.Column( db.Float, default=0 ,  nullable=True, unique=False,comment='total prices' )
    type=db.Column( db.Integer, default=0 ,  nullable=True, unique=False,comment='支付类型' )
    status=db.Column( db.VARCHAR(255),  nullable=True, unique=False,comment='order status' )
    address=db.Column( db.VARCHAR(255),  nullable=True, unique=False,comment='address' )
    tel=db.Column( db.VARCHAR(255),  nullable=True, unique=False,comment='phone number' )
    consignee=db.Column( db.VARCHAR(255),  nullable=True, unique=False,comment='consignee' )
    remark=db.Column( db.VARCHAR(255),  nullable=True, unique=False,comment='remark' )
    addtime=db.Column( db.DateTime,  nullable=True, unique=False,comment='creation time' )
    userid=db.Column( db.BigInteger, default=0 ,  nullable=True, unique=False,comment='Userid' )
    tablename=db.Column( db.VARCHAR(255),  nullable=True, unique=False,comment='Product table name' )
    logistics=db.Column( db.Text,  nullable=True, unique=False,comment='logistics' )
    sfsh=db.Column( db.VARCHAR(255),default='待审核', nullable=True, unique=False,comment='YesNo审核' )
    shhf=db.Column( db.Text,  nullable=True, unique=False,comment='Review reply' )
    role=db.Column( db.VARCHAR(255),  nullable=True, unique=False,comment='User role' )
    couponnumber=db.Column( db.VARCHAR(255),  nullable=True, unique=False,comment='券编号' )
    discountamount=db.Column( db.Float,default=0 ,  nullable=True, unique=False,comment='优惠额' )
    orderno=db.Column( db.VARCHAR(255),  nullable=True, unique=False,comment='统一order reference' )
    returnreason=db.Column( db.VARCHAR(255),  nullable=True, unique=False,comment='reason for return' )

class newstype(Base_model):
    __doc__ = u'''newstype'''
    __tablename__ = 'newstype'



    __authTables__={}
    __authPeople__='No'
    __authSeparate__='No'
    __thumbsUp__='No'
    __intelRecom__='No'
    __browseClick__='No'
    __foreEndListAuth__='No'
    __foreEndList__='No'
    __isAdmin__='No'
    id = db.Column(db.BigInteger, primary_key=True,autoincrement=False,comment='主键')
    addtime = db.Column(TIMESTAMP, server_default=text('CURRENT_TIMESTAMP'), server_onupdate=text('CURRENT_TIMESTAMP'))
    typename=db.Column( db.VARCHAR(255),  nullable=True, unique=False,comment='Category name' )

class news(Base_model):
    __doc__ = u'''news'''
    __tablename__ = 'news'



    __authTables__={}
    __authPeople__='No'
    __authSeparate__='No'
    __thumbsUp__='No'
    __intelRecom__='No'
    __browseClick__='No'
    __foreEndListAuth__='No'
    __foreEndList__='Yes'
    __isAdmin__='No'
    id = db.Column(db.BigInteger, primary_key=True,autoincrement=False,comment='主键')
    addtime = db.Column(TIMESTAMP, server_default=text('CURRENT_TIMESTAMP'), server_onupdate=text('CURRENT_TIMESTAMP'))
    title=db.Column( db.VARCHAR(255), nullable=False, unique=False,comment='title' )
    introduction=db.Column( db.Text,  nullable=True, unique=False,comment='简介' )
    picture=db.Column( db.Text, nullable=False, unique=False,comment='picture' )
    content=db.Column( db.Text, nullable=False, unique=False,comment='content' )
    name=db.Column( db.VARCHAR(255),  nullable=True, unique=False,comment='publisher' )
    headportrait=db.Column( db.Text,  nullable=True, unique=False,comment='Profile Photo' )
    typename=db.Column( db.VARCHAR(255),  nullable=True, unique=False,comment='Category name' )
    storeupnum=db.Column( db.Integer,default=0 ,  nullable=True, unique=False,comment='Number of collections' )

class chat(Base_model):
    __doc__ = u'''chat'''
    __tablename__ = 'chat'



    __authTables__={}
    __foreEndListAuth__='Yes'
    id = db.Column(db.BigInteger, primary_key=True,autoincrement=False,comment='主键')
    addtime = db.Column(TIMESTAMP, server_default=text('CURRENT_TIMESTAMP'), server_onupdate=text('CURRENT_TIMESTAMP'))
    userid=db.Column( db.BigInteger, default=0 , nullable=False, unique=False,comment='Userid' )
    adminid=db.Column( db.BigInteger, default=0 ,  nullable=True, unique=False,comment='administratorid' )
    ask=db.Column( db.Text,  nullable=True, unique=False,comment='提问' )
    reply=db.Column( db.Text,  nullable=True, unique=False,comment='回复' )
    isreply=db.Column( db.Integer, default=0 ,  nullable=True, unique=False,comment='Whether to reply or not' )
    isread=db.Column( db.Integer,default=0 ,  nullable=True, unique=False,comment='read/unread(1:read,0:unread)' )
    uname=db.Column( db.VARCHAR(255),  nullable=True, unique=False,comment='User Name' )
    uimage=db.Column( db.Text,  nullable=True, unique=False,comment='UserProfile Photo' )
    type=db.Column( db.Integer,default=1 ,  nullable=True, unique=False,comment='content类型(1:文本,2:picture,3:视频,4:文件,5:表情)' )

class syslog(Base_model):
    __doc__ = u'''syslog'''
    __tablename__ = 'syslog'



    __authTables__={}
    id = db.Column(db.BigInteger, primary_key=True,autoincrement=False,comment='主键')
    addtime = db.Column(TIMESTAMP, server_default=text('CURRENT_TIMESTAMP'), server_onupdate=text('CURRENT_TIMESTAMP'))
    username=db.Column( db.VARCHAR(255), nullable=False, unique=False,comment='User Name' )
    operation=db.Column( db.VARCHAR(255), nullable=False, unique=False,comment='User Operation' )
    method=db.Column( db.VARCHAR(255),  nullable=True, unique=False,comment='Request method' )
    params=db.Column( db.Text,  nullable=True, unique=False,comment='请求参数' )
    time=db.Column( db.BigInteger, default=0 ,  nullable=True, unique=False,comment='Request duration (milliseconds)' )
    ip=db.Column( db.VARCHAR(255),  nullable=True, unique=False,comment='IP address' )

class cart(Base_model):
    __doc__ = u'''cart'''
    __tablename__ = 'cart'



    __authTables__={}
    __authSeparate__='Yes'
    id = db.Column(db.BigInteger, primary_key=True,autoincrement=False,comment='主键')
    addtime = db.Column(TIMESTAMP, server_default=text('CURRENT_TIMESTAMP'), server_onupdate=text('CURRENT_TIMESTAMP'))
    tablename=db.Column( db.VARCHAR(255),  nullable=True, unique=False,comment='Product table name' )
    userid=db.Column( db.BigInteger, default=0 , nullable=False, unique=False,comment='Userid' )
    goodid=db.Column( db.BigInteger, default=0 , nullable=False, unique=False,comment='Product ID' )
    goodname=db.Column( db.VARCHAR(255),  nullable=True, unique=False,comment='name' )
    picture=db.Column( db.Text,  nullable=True, unique=False,comment='picture' )
    buynumber=db.Column( db.Integer, default=0 , nullable=False, unique=False,comment='purchase quantity' )
    price=db.Column( db.Float, default=0 ,  nullable=True, unique=False,comment='unit price' )
    goodtype=db.Column( db.VARCHAR(255),  nullable=True, unique=False,comment='类型' )

class address(Base_model):
    __doc__ = u'''address'''
    __tablename__ = 'address'



    __authTables__={}
    __authSeparate__='Yes'
    __foreEndListAuth__='Yes'
    id = db.Column(db.BigInteger, primary_key=True,autoincrement=False,comment='主键')
    addtime = db.Column(TIMESTAMP, server_default=text('CURRENT_TIMESTAMP'), server_onupdate=text('CURRENT_TIMESTAMP'))
    userid=db.Column( db.BigInteger, default=0 , nullable=False, unique=False,comment='Userid' )
    address=db.Column( db.VARCHAR(255), nullable=False, unique=False,comment='address' )
    name=db.Column( db.VARCHAR(255), nullable=False, unique=False,comment='consignee' )
    phone=db.Column( db.VARCHAR(255), nullable=False, unique=False,comment='phone number' )
    isdefault=db.Column( db.VARCHAR(255), nullable=False, unique=False,comment='YesNoDefault address[Yes/No]' )

class coupon(Base_model):
    __doc__ = u'''coupon'''
    __tablename__ = 'coupon'



    __authTables__={}
    __authSeparate__='Yes'
    __foreEndListAuth__='Yes'
    id = db.Column(db.BigInteger, primary_key=True,autoincrement=False,comment='主键')
    addtime = db.Column(TIMESTAMP, server_default=text('CURRENT_TIMESTAMP'), server_onupdate=text('CURRENT_TIMESTAMP'))
    userid=db.Column( db.BigInteger, default=0 , nullable=False, unique=False,comment='Userid' )
    name=db.Column( db.VARCHAR(255), nullable=False, unique=False,comment='name' )
    type=db.Column( db.VARCHAR(255), nullable=False, unique=False,comment='券类型' )
    tablename=db.Column( db.VARCHAR(255),  nullable=True, unique=False,comment='表名' )
    fullamount=db.Column( db.Float,default=0 , nullable=False, unique=False,comment='满额' )
    discountamount=db.Column( db.Float,default=0 , nullable=False, unique=False,comment='优惠额' )
    startime=db.Column( db.DateTime, nullable=False, unique=False,comment='生效时间' )
    endtime=db.Column( db.DateTime, nullable=False, unique=False,comment='过期时间' )
    remark=db.Column( db.VARCHAR(255),  nullable=True, unique=False,comment='remark' )

class mycoupon(Base_model):
    __doc__ = u'''mycoupon'''
    __tablename__ = 'mycoupon'



    __authTables__={}
    __authSeparate__='Yes'
    __foreEndListAuth__='Yes'
    id = db.Column(db.BigInteger, primary_key=True,autoincrement=False,comment='主键')
    addtime = db.Column(TIMESTAMP, server_default=text('CURRENT_TIMESTAMP'), server_onupdate=text('CURRENT_TIMESTAMP'))
    userid=db.Column( db.BigInteger, default=0 , nullable=False, unique=False,comment='Userid' )
    couponid=db.Column( db.BigInteger, default=0 , nullable=False, unique=False,comment='Couponid' )
    name=db.Column( db.VARCHAR(255), nullable=False, unique=False,comment='name' )
    couponnumber=db.Column( db.VARCHAR(255), nullable=False, unique=False,comment='券编号' )
    tablename=db.Column( db.VARCHAR(255),  nullable=True, unique=False,comment='表名' )
    fullamount=db.Column( db.Float,default=0 , nullable=False, unique=False,comment='满额' )
    discountamount=db.Column( db.Float,default=0 , nullable=False, unique=False,comment='优惠额' )
    startime=db.Column( db.DateTime,  nullable=True, unique=False,comment='生效时间' )
    endtime=db.Column( db.DateTime,  nullable=True, unique=False,comment='过期时间' )
    type=db.Column( db.VARCHAR(255),  nullable=True, unique=False,comment='Coupon类型' )
    remark=db.Column( db.VARCHAR(255),  nullable=True, unique=False,comment='remark' )
    status=db.Column( db.VARCHAR(255),  nullable=True, unique=False,comment='status' )

class chargerecord(Base_model):
    __doc__ = u'''chargerecord'''
    __tablename__ = 'chargerecord'



    __authTables__={}
    __authSeparate__='Yes'
    id = db.Column(db.BigInteger, primary_key=True,autoincrement=False,comment='主键')
    addtime = db.Column(TIMESTAMP, server_default=text('CURRENT_TIMESTAMP'), server_onupdate=text('CURRENT_TIMESTAMP'))
    userid=db.Column( db.BigInteger, default=0 , nullable=False, unique=False,comment='Userid' )
    username=db.Column( db.VARCHAR(255), nullable=False, unique=False,comment='User Name' )
    role=db.Column( db.VARCHAR(255), nullable=False, unique=False,comment='role' )
    amount=db.Column( db.Float, default=0 , nullable=False, unique=False,comment='amount' )

class storeup(Base_model):
    __doc__ = u'''storeup'''
    __tablename__ = 'storeup'



    __authTables__={}
    __authSeparate__='Yes'
    id = db.Column(db.BigInteger, primary_key=True,autoincrement=False,comment='主键')
    addtime = db.Column(TIMESTAMP, server_default=text('CURRENT_TIMESTAMP'), server_onupdate=text('CURRENT_TIMESTAMP'))
    userid=db.Column( db.BigInteger, default=0 , nullable=False, unique=False,comment='Userid' )
    refid=db.Column( db.BigInteger, default=0 ,  nullable=True, unique=False,comment='Product ID' )
    tablename=db.Column( db.VARCHAR(255),  nullable=True, unique=False,comment='表名' )
    name=db.Column( db.VARCHAR(255), nullable=False, unique=False,comment='name' )
    picture=db.Column( db.Text,  nullable=True, unique=False,comment='picture' )
    type=db.Column( db.VARCHAR(255),  nullable=True, unique=False,comment='类型' )
    inteltype=db.Column( db.VARCHAR(255),  nullable=True, unique=False,comment='Recommend类型' )
    remark=db.Column( db.VARCHAR(255),  nullable=True, unique=False,comment='remark' )

class sensitivewords(Base_model):
    __doc__ = u'''sensitivewords'''
    __tablename__ = 'sensitivewords'



    __authTables__={}
    id = db.Column(db.BigInteger, primary_key=True,autoincrement=False,comment='主键')
    addtime = db.Column(TIMESTAMP, server_default=text('CURRENT_TIMESTAMP'), server_onupdate=text('CURRENT_TIMESTAMP'))
    content=db.Column( db.VARCHAR(255),  nullable=True, unique=False,comment='content' )

class discussremaishangpin(Base_model):
    __doc__ = u'''discussremaishangpin'''
    __tablename__ = 'discussremaishangpin'



    __authTables__={}
    id = db.Column(db.BigInteger, primary_key=True,autoincrement=False,comment='主键')
    addtime = db.Column(TIMESTAMP, server_default=text('CURRENT_TIMESTAMP'), server_onupdate=text('CURRENT_TIMESTAMP'))
    refid=db.Column( db.BigInteger, default=0 , nullable=False, unique=False,comment='关联表id' )
    userid=db.Column( db.BigInteger, default=0 , nullable=False, unique=False,comment='Userid' )
    avatarurl=db.Column( db.Text,  nullable=True, unique=False,comment='Profile Photo' )
    nickname=db.Column( db.VARCHAR(255),  nullable=True, unique=False,comment='User Name' )
    content=db.Column( db.Text, nullable=False, unique=False,comment='comment content' )
    score=db.Column( db.Float, default=0 ,  nullable=True, unique=False,comment='Score' )
    reply=db.Column( db.Text,  nullable=True, unique=False,comment='reply content' )
    thumbsupnum=db.Column( db.Integer,default=0 ,  nullable=True, unique=False,comment='赞' )
    crazilynum=db.Column( db.Integer,default=0 ,  nullable=True, unique=False,comment='踩' )
    istop=db.Column( db.Integer,default=0 ,  nullable=True, unique=False,comment='置顶(1:置顶,0:非置顶)' )
    tuserids=db.Column( db.Text,  nullable=True, unique=False,comment='赞Userids' )
    cuserids=db.Column( db.Text,  nullable=True, unique=False,comment='踩Userids' )

