const base = {
	get() {
		return {
			url : "http://localhost:8080/python56316v4v/",
			name: "python56316v4v",
			// Exit到Main Page链接
			indexUrl: 'http://localhost:8080/front/dist/index.html'
		};
	},
	getProjectName(){
		return {
			projectName: "Retail System Solution"
		} 
	},
	getUsersName(){
		return {
			usersname: ''
		}
	},
	getPay(){
		return {
			payList: [
				{
					roleName: 'remaishangpin',
					tableName: 'Hot Product',
					hasMerchant: true
				},
			]
		}
	},
	getBgName() {
		return {
			bgNameList: [
				{
					name: 'Back-end Login Page',
					value: 'bLoginBackgroundImg'
				},
				{
					name: 'Back-end registration page',
					value: 'bRegisterBackgroundImg'
				},
				{
					name: 'Backstage Main Page',
					value: 'bIndexBackgroundImg'
				},
				{
					name: 'Back-end header logo',
					value: 'bTopLogo'
				},
				{
					name: 'Backstage Main Page LOGO',
					value: 'bHomeLogo'
				},
				{
					name: 'Front desk Login page',
					value: 'fLoginBackgroundImg'
				},
				{
					name: 'Front desk registration page',
					value: 'fRegisterBackgroudImg'
				},
				{
					name: 'Front desk header logo',
					value: 'fTopLogo'
				},
				{
					name: 'APPLogin页',
					value: 'appLoginBackgroundImg'
				},
				{
					name: 'APP注册页',
					value: 'appRegisterBackgroudImg'
				},
				{
					name: 'APPLogin页LOGO',
					value: 'appLoginLogo'
				},
				{
					name: 'APP注册页LOGO',
					value: 'appRegLogo'
				},
			]
		}
	}
}
export default base
