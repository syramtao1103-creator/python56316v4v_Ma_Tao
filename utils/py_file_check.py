#coding:utf-8
__author__ = "ila"

def pyFileCheck(fileName)->bool:
    '''
    check current file is or not py file
    :param fileName:
    :return:
    '''
    if type(fileName)!=type(""):
        return False
    if fileName[-3:]==".py":
        return True
    else:
        return False