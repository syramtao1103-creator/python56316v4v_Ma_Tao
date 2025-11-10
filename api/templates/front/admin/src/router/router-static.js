import Vue from 'vue';
//配置路由
import VueRouter from 'vue-router'
Vue.use(VueRouter);
//1.创建组件
import Index from '@/views/index'
import Home from '@/views/home'
import Login from '@/views/login'
import NotFound from '@/views/404'
import UpdatePassword from '@/views/update-password'
import pay from '@/views/pay'
import register from '@/views/register'
import center from '@/views/center'
	import news from '@/views/modules/news/list'
	import coupon from '@/views/modules/coupon/list'
	import sensitivewords from '@/views/modules/sensitivewords/list'
	import discussremaishangpin from '@/views/modules/discussremaishangpin/list'
	import syslog from '@/views/modules/syslog/list'
	import rukuxinxi from '@/views/modules/rukuxinxi/list'
	import yonghu from '@/views/modules/yonghu/list'
	import shangpinfenlei from '@/views/modules/shangpinfenlei/list'
	import chat from '@/views/modules/chat/list'
	import chargerecord from '@/views/modules/chargerecord/list'
	import remaishangpin from '@/views/modules/remaishangpin/list'
	import orders from '@/views/modules/orders/list'
	import newstype from '@/views/modules/newstype/list'
	import config from '@/views/modules/config/list'

//2.配置路由   注意：名字
export const routes = [{
	path: '/',
	name: 'System Main Page',
	component: Index,
	children: [{
		// 这里不设置值，Yes把main作为默认页面
		path: '/',
		name: 'System Main Page',
		component: Home,
		meta: {icon:'', title:'center', affix: true}
	}, {
		path: '/updatePassword',
		name: 'Change Password',
		component: UpdatePassword,
		meta: {icon:'', title:'updatePassword'}
	}, {
		path: '/pay',
		name: '支付',
		component: pay,
		meta: {icon:'', title:'pay'}
	}, {
		path: '/center',
		name: 'Personal Information',
		component: center,
		meta: {icon:'', title:'center'}
	}
	,{
		path: '/news',
		name: 'Announcement and Information',
		component: news
	}
	,{
		path: '/coupon',
		name: 'Coupon',
		component: coupon
	}
	,{
		path: '/sensitivewords',
		name: 'Sensitive Words',
		component: sensitivewords
	}
	,{
		path: '/discussremaishangpin',
		name: 'Hot Product Reviews',
		component: discussremaishangpin
	}
	,{
		path: '/syslog',
		name: 'System Log',
		component: syslog
	}
	,{
		path: '/rukuxinxi',
		name: 'Inbound Information',
		component: rukuxinxi
	}
	,{
		path: '/yonghu',
		name: 'User',
		component: yonghu
	}
	,{
		path: '/shangpinfenlei',
		name: 'Goods Category',
		component: shangpinfenlei
	}
	,{
		path: '/chat',
		name: 'Intelligent Customer Service',
		component: chat
	}
	,{
		path: '/chargerecord',
		name: 'Recharge Record',
		component: chargerecord
	}
	,{
		path: '/remaishangpin',
		name: 'Hot Product',
		component: remaishangpin
	}
	,{
		path: '/orders/:status',
		name: 'Order Management',
		component: orders
	}
	,{
		path: '/newstype',
		name: 'Information Classification',
		component: newstype
	}
	,{
		path: '/config/:type',
		name: 'configuration management',
		component: config
	}
	]
	},
	{
		path: '/login',
		name: 'login',
		component: Login,
		meta: {icon:'', title:'login'}
	},
	{
		path: '/register',
		name: 'register',
		component: register,
		meta: {icon:'', title:'register'}
	},
	{
		path: '*',
		component: NotFound
	}
]
//3.实例化VueRouter  注意：名字
const router = new VueRouter({
	mode: 'hash',
	/*hash模式改为history*/
	routes // （缩写）相当于 routes: routes
})
const originalPush = VueRouter.prototype.push
//Modify原型对象中的push方法
VueRouter.prototype.push = function push(location) {
	return originalPush.call(this, location).catch(err => err)
}
export default router;
