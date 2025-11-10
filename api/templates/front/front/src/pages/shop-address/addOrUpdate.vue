<template>
	<div :style='{"width":"100%","padding":"20px 7%","margin":"10px auto","position":"relative","background":"none"}'>
		<el-form class="add-update-preview" ref="form" :model="form" :rules="rules" label-width="200px">
			<el-form-item :style='{"padding":"0","margin":"0 0 20px","background":"none"}' label="联系人" prop="name">
				<el-input v-model="form.name" placeholder="联系人"></el-input>
			</el-form-item>
			<el-form-item :style='{"padding":"0","margin":"0 0 20px","background":"none"}' label="手机号码" prop="phone">
				<el-input v-model="form.phone" placeholder="手机号码"></el-input>
			</el-form-item>
			<el-form-item :style='{"padding":"0","margin":"0 0 20px","background":"none"}' label="默认address">
				<el-radio-group v-model="form.isdefault">
					<el-radio label="Yes"></el-radio>
					<el-radio label="No"></el-radio>
				</el-radio-group>
			</el-form-item>
			<el-form-item :style='{"padding":"0","margin":"0 0 20px","background":"none"}' label="address">
				<el-cascader v-model="value" :options="options" @change="handleChange" :props="{value:'label'}" />
			</el-form-item>
			<el-form-item :style='{"padding":"0","margin":"0 0 20px","background":"none"}' label="详细address">
				<el-input v-model="address" placeholder="详细address"></el-input>
			</el-form-item>
			<el-form-item :style='{"width":"100%","padding":"0","margin":"20px auto","textAlign":"center"}'>
				<el-button class="submitBtn" type="primary" @click="onSubmit('form')">
					<span class="icon iconfont icon-xiugai2"></span>
					<span class="text">Add</span>
				</el-button>
				<el-button v-if="!isBuy" class="closeBtn" @click="goBack">
					<span class="icon iconfont icon-shanchu7"></span>
					<span class="text">cancel</span>
				</el-button>
			</el-form-item>
		</el-form>
	</div>
</template>

<script>
	import { Loading } from 'element-ui';
	export default {
		//数据集合
		data() {
			return {
				form: {
					userid: Number(localStorage.getItem('frontUserid')),
					name: localStorage.getItem('username'),
					phone: '',
					isdefault: 'Yes',
					address: ''
				},
				rules: {
					name: [{ required: true, message: '请输入联系人', trigger: 'blur' }],
					phone: [
						{ required: true, message: '请输入手机号码', trigger: 'blur' },
						{ required: true, validator: this.$validate.isMobile, trigger: 'blur' }
					],
					address: [{ required: true, message: 'Please select the delivery address', trigger: 'blur' }]
				},
				value: [],
				options: this.$config.cityList,
				address: '',
				isEdit: false,
				isBuy: false
			}
		},
		created() {
			if (this.$route.query.id != undefined) {
				this.isEdit = true;
				this.form = Object.assign({}, JSON.parse(this.$route.query.editObj));
				if(this.form.address) {
					let arr = this.form.address.split('-')
					this.value = [arr[0],arr[1],arr[2]]
					this.address = arr[3]
				}
			}
		},
		//方法集合
		methods: {
			buyAdd(){
				this.isBuy = true
			},
			onSubmit(formName) {
				if(!this.value.length) {
					this.$message.error('请选择省市区')
					return false
				}
				if(!this.address) {
					this.$message.error('请输入详细address')
					return false
				}
				this.form.address = this.value.join('-') + '-' + this.address
				this.$refs[formName].validate((valid) => {
					if (valid) {
						this.$http.post(`address/${this.isEdit ? 'update' : 'add'}`, this.form).then(res => {
							if (res.data.code == 0) {
								this.$message({
									message: `${this.isEdit ? '更新' : 'Add'}成功`,
									type: 'success',
									duration: 1500,
									onClose: () => {
										if(this.isBuy){
											this.$emit('change')
										}else{
											this.$router.go(-1);
									  }
									}
								});
							}
						});
					} else {
						return false;
					}
				});
			},
			getAddr() {
				if (this.address == '') {
					this.$message({
						message: 'addresscan not be empty',
						type: 'error',
						duration: 1500
					});
					return;
				}
				this.form.address = this.address;
				this.dialogVisible = false;
			},
			goBack() {
				this.$router.go(-1);
			},
		}
	}
</script>

<style rel="stylesheet/scss" lang="scss" scoped>
	.add-update-preview .el-form-item /deep/ .el-form-item__label {
		padding: 0 10px 0 0;
		color: #333;
		font-weight: 500;
		width: 200px;
		font-size: 16px;
		line-height: 40px;
		text-align: right;
	}
	
	.add-update-preview .el-form-item /deep/ .el-form-item__content {
		margin-left: 200px;
	}
	
	.add-update-preview .el-input /deep/ .el-input__inner {
		border: 1px solid #ddd;
		border-radius: 4px;
		padding: 0 12px;
		box-shadow: none;
		outline: none;
		color: #666;
		width: 100%;
		font-size: 16px;
		height: 40px;
	}
	
	.add-update-preview .el-select /deep/ .el-input__inner {
		border: 1px solid #ddd;
		border-radius: 4px;
		padding: 0 10px;
		box-shadow: none;
		outline: none;
		color: rgba(64, 158, 255, 1);
		width: 100%;
		font-size: 14px;
		height: 40px;
	}
	
	.add-update-preview .el-date-editor /deep/ .el-input__inner {
		border: 1px solid #ddd;
		border-radius: 4px;
		padding: 0 10px 0 30px;
		box-shadow: none;
		outline: none;
		color: #666;
		width: 100%;
		font-size: 16px;
		height: 40px;
	}
	
	.add-update-preview /deep/ .el-upload--picture-card {
		background: transparent;
		border: 0;
		border-radius: 0;
		width: auto;
		height: auto;
		line-height: initial;
		vertical-align: middle;
	}
	
	.add-update-preview /deep/ .upload .upload-img {
		border: 1px solid #ddd;
		cursor: pointer;
		border-radius: 6px;
		color: #999;
		width: 100px;
		font-size: 32px;
		line-height: 100px;
		text-align: center;
		height: 100px;
	}
	
	.add-update-preview /deep/ .el-upload-list .el-upload-list__item {
		border: 1px solid #ddd;
		cursor: pointer;
		border-radius: 6px;
		color: #999;
		width: 100px;
		font-size: 32px;
		line-height: 100px;
		text-align: center;
		height: 100px;
	}
	
	.add-update-preview /deep/ .el-upload .el-icon-plus {
		border: 1px solid #ddd;
		cursor: pointer;
		border-radius: 6px;
		color: #999;
		width: 100px;
		font-size: 32px;
		line-height: 100px;
		text-align: center;
		height: 100px;
	}
	
	.add-update-preview .el-textarea /deep/ .el-textarea__inner {
		border: 1px solid #ddd;
		border-radius: 4px;
		padding: 12px;
		box-shadow: none;
		outline: none;
		color: #666;
		width: 100%;
		font-size: 16px;
		height: auto;
	}
    .map{
        height: 50vh;
    }
	.add-update-preview .submitBtn {
		border: 0;
		cursor: pointer;
		border-radius: 4px;
		padding: 0 15px;
		margin: 0 20px 0 0;
		outline: none;
		background: #009899;
		display: inline-block;
		width: auto;
		font-size: 14px;
		line-height: 40px;
		height: 40px;
		.icon {
			color: rgba(255, 255, 255, 1);
		}
		.text {
			color: rgba(255, 255, 255, 1);
			font-size: 16px;
		}
	}
	.add-update-preview .submitBtn:hover {
		opacity: 0.7;
		.icon {
			color: #fff;
		}
		.text {
			color: #fff;
		}
	}
	.add-update-preview .closeBtn {
		border: 0;
		cursor: pointer;
		padding: 0 15px;
		margin: 0 20px 0 0;
		display: inline-block;
		font-size: 16px;
		line-height: 40px;
		border-radius: 4px;
		outline: none;
		background: #999;
		width: auto;
		min-width: 100px;
		height: 40px;
		.icon {
			color: #fff;
			font-size: 18px;
		}
		.text {
			color: #fff;
			font-size: 16px;
		}
	}
	.add-update-preview .closeBtn:hover {
		opacity: 0.7;
		.icon {
			color: #fff;
		}
		.text {
			color: #fff;
		}
	}
</style>
